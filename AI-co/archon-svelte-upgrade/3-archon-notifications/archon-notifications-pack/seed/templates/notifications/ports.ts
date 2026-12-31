export type Channel = 'email' | 'sms' | 'push';

export interface OutboundMessage {
  deliveryId: string; // idempotency key and custom_ref
  to: string;
  subject?: string;
  text: string;
  html?: string;
}

export type SendOutcome =
  | { kind: 'accepted'; providerMessageId: string; costUnits?: number }
  | { kind: 'suppressed'; code: string }
  | { kind: 'rejected'; code: string }   // permanent: never retry
  | { kind: 'retryable'; code: string }  // provider definitely did not send
  | { kind: 'unknown'; code: string };   // may or may not have sent

export interface ChannelProvider {
  readonly name: string;
  readonly channel: Channel;
  /** True only if the provider de-duplicates a repeated request by key. */
  readonly idempotent: boolean;
  send(msg: OutboundMessage): Promise<SendOutcome>;
}
