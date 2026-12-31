const BASIC = new Set('@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !"#¤%&\'()*+,-./0123456789:;<=>?¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà');
const EXT = new Set('^{}\\[~]|€\f'); // two septets each

/** Replace common "smart" punctuation; provider strips non-GSM characters when Unicode is off. */
export function toGsm(input: string): string {
  return input.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, '-').replace(/…/g, '...').replace(/\u00a0/g, ' ')
    .replace(/./gsu, (ch) => {
      if (BASIC.has(ch) || EXT.has(ch)) return ch;
      const plain = ch.normalize('NFD').replace(/\p{M}/gu, '');
      return [...plain].every((c) => BASIC.has(c)) ? plain : ch;
    });
}

export function smsSegments(text: string): { encoding: 'gsm7' | 'ucs2'; parts: number } {
  const chars = [...text];
  const gsm = chars.every((c) => BASIC.has(c) || EXT.has(c));
  // Units per character, so that a 2-unit character is never split across parts.
  const units = chars.map((c) => (gsm ? (EXT.has(c) ? 2 : 1) : c.length));
  const total = units.reduce((a, b) => a + b, 0);
  const [single, multi] = gsm ? [160, 153] : [70, 67];
  let parts = total === 0 ? 0 : 1;
  if (total > single) {
    let used = 0;
    for (const u of units) {
      if (used + u > multi) { parts++; used = 0; }
      used += u;
    }
  }
  return { encoding: gsm ? 'gsm7' : 'ucs2', parts };
}
