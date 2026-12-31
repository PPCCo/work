/** Next instant outside [startHour, endHour) local time. Handles windows that cross midnight and DST. */
export function nextAllowed(now: Date, timeZone: string, startHour = 20, endHour = 8): Date {
  const fmt = new Intl.DateTimeFormat('en-GB', { timeZone, hour: '2-digit', hourCycle: 'h23' });
  const quiet = (d: Date) => {
    const h = Number(fmt.format(d));
    return startHour > endHour ? h >= startHour || h < endHour : h >= startHour && h < endHour;
  };
  if (!quiet(now)) return now;
  const step = 15 * 60_000;
  let t = Math.ceil(now.getTime() / step) * step;
  while (quiet(new Date(t))) t += step;
  return new Date(t);
}
