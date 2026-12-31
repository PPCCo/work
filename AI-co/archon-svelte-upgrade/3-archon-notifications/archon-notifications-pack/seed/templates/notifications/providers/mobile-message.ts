import { z } from 'zod';
import type { ChannelProvider, OutboundMessage, SendOutcome } from '../ports.js';

const Result = z.object({
  results: z.array(z.object({
    status: z.string(),
    message_id: z.string().optional(),
    cost: z.coerce.number().optional(),
  })).min(1),
});

export function mobileMessage(cfg: {
  username: string; password: string; sender: string;
  fetch?: typeof fetch; timeoutMs?: number;
}): ChannelProvider {
  const http = cfg.fetch ?? fetch;
  const auth = 'Basic ' + Buffer.from(`${cfg.username}:${cfg.password}`).toString('base64');
  return {
    name: 'mobile-message',
    channel: 'sms',
    idempotent: true,
    async send(m: OutboundMessage): Promise<SendOutcome> {
      let res: Response;
      try {
        res = await http('https://api.mobilemessage.com.au/v1/messages', {
          method: 'POST',
          redirect: 'error',
          signal: AbortSignal.timeout(cfg.timeoutMs ?? 15_000),
          headers: { Authorization: auth, 'Content-Type': 'application/json', 'Idempotency-Key': m.deliveryId },
          body: JSON.stringify({
            enable_unicode: false,
            max_parts: 2,
            shorten_urls: false, // never let an account default rewrite signing links
            messages: [{ to: m.to, message: m.text, sender: cfg.sender, custom_ref: m.deliveryId }],
          }),
        });
      } catch {
        return { kind: 'unknown', code: 'network' };
      }
      if (res.status === 429) return { kind: 'retryable', code: 'http_429' };
      if (res.status === 409) return { kind: 'unknown', code: 'in_flight' };
      if (res.status >= 500) return { kind: 'unknown', code: `http_${res.status}` };
      // 401/403 are configuration or credit faults: retry, then dead-letter and alert.
      if (res.status === 401 || res.status === 403) return { kind: 'retryable', code: `http_${res.status}` };
      if (!res.ok) return { kind: 'rejected', code: `http_${res.status}` };
      const parsed = Result.safeParse(await res.json().catch(() => null));
      if (!parsed.success) return { kind: 'unknown', code: 'bad_response' };
      const r = parsed.data.results[0]!;
      if (r.status === 'success' && r.message_id) {
        return { kind: 'accepted', providerMessageId: r.message_id, costUnits: r.cost };
      }
      if (r.status === 'blocked') return { kind: 'suppressed', code: 'provider_unsubscribed' };
      return { kind: 'rejected', code: 'provider_error' };
    },
  };
}
