import { Resend } from 'resend';
import type { ChannelProvider, SendOutcome } from '../ports.js';

const RETRY = new Set(['rate_limit_exceeded', 'daily_quota_exceeded', 'monthly_quota_exceeded', 'missing_api_key', 'invalid_api_key', 'restricted_api_key']);
const UNKNOWN = new Set(['application_error', 'internal_server_error', 'concurrent_idempotent_requests']);

export function resendEmail(cfg: { apiKey: string; from: string; replyTo?: string }): ChannelProvider {
  const client = new Resend(cfg.apiKey);
  return {
    name: 'resend',
    channel: 'email',
    idempotent: true,
    async send(m): Promise<SendOutcome> {
      try {
        // The SDK returns { data, error }; it does not throw on API errors.
        const { data, error } = await client.emails.send(
          { from: cfg.from, to: [m.to], subject: m.subject ?? '', text: m.text, html: m.html, replyTo: cfg.replyTo },
          { idempotencyKey: m.deliveryId },
        );
        if (data) return { kind: 'accepted', providerMessageId: data.id };
        const code = String(error?.name ?? 'unknown_error');
        if (RETRY.has(code)) return { kind: 'retryable', code };
        if (UNKNOWN.has(code)) return { kind: 'unknown', code };
        return { kind: 'rejected', code };
      } catch {
        return { kind: 'unknown', code: 'network' };
      }
    },
  };
}
