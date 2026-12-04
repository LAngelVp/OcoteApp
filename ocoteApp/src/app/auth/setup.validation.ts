import { ValidatorFn } from '@angular/forms';

export function setupTrim(value: string): string {
  return value.replace(/^[\u0009-\u000d\u001c-\u0020\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]+|[\u0009-\u000d\u001c-\u0020\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]+$/gu, '');
}

export function setupLength(min: number, max: number, trim = false): ValidatorFn {
  return control => {
    const value = typeof control.value === 'string' ? control.value : '';
    const length = Array.from(trim ? setupTrim(value) : value).length;
    return length < min || length > max ? { length: { min, max } } : null;
  };
}

export function localPasswordValid(value: string): boolean {
  const digits = [[178, 179], [185, 185], [4969, 4977], [6618, 6618], [8304, 8304],
    [8308, 8313], [8320, 8329], [9312, 9320], [9332, 9340], [9352, 9360], [9450, 9450],
    [9461, 9469], [9471, 9471], [10102, 10110], [10112, 10120], [10122, 10130],
    [68160, 68163], [69216, 69224], [69714, 69722], [127232, 127242]];
  const characters = Array.from(value);
  const digit = characters.some(character => /\p{Nd}/u.test(character) || digits.some(
    ([min, max]) => character.codePointAt(0)! >= min && character.codePointAt(0)! <= max,
  ));
  return characters.length >= 14 && characters.length <= 128 && !/[\u0000-\u001f\u007f]/.test(value)
    && [/\p{Lowercase}/u.test(value), /\p{Uppercase}/u.test(value), digit,
      /[^\p{L}\p{N}]/u.test(value)].filter(Boolean).length >= 3;
}

export function approvedAddressValid(value: string): boolean {
  const address = setupTrim(value);
  if (/^\d+\.\d+\.\d+\.\d+$/.test(address)) {
    const parts = address.split('.');
    return parts.every(part => Number(part) <= 255 && (part.length === 1 || !part.startsWith('0')))
      && parts.some(part => Number(part) !== 0) && !(Number(parts[0]) >= 224 && Number(parts[0]) <= 239);
  }
  if (!address.includes(':')) return false;
  const [base, scope, extra] = address.split('%');
  if (extra !== undefined || (scope !== undefined && !scope)) return false;
  try {
    const canonical = new URL(`https://[${base}]/`).hostname.toLowerCase();
    const first = parseInt(canonical.slice(1).split(':')[0], 16);
    return canonical !== '[::]' && !(first >= 0xff00 && first <= 0xffff);
  } catch { return false; }
}

export const setupEmail: ValidatorFn = control => /^[^\s@]+@[^\s@]+\.[^\s@]+$/u.test(setupTrim(control.value ?? '')) ? null : { email: true };
export const setupPort: ValidatorFn = control => Number.isInteger(control.value) && control.value >= 1 && control.value <= 65535 ? null : { port: true };
export const setupHost: ValidatorFn = control => {
  const value = setupTrim(control.value ?? '');
  const parts = value.split('.');
  let literal = /^\d+\.\d+\.\d+\.\d+$/.test(value)
    && parts.every(part => Number(part) <= 255 && (part.length === 1 || !part.startsWith('0')));
  try { if (value.includes(':')) { new URL(`https://[${value}]/`); literal = true; } } catch {}
  return /^[a-zA-Z0-9.:-]+$/.test(value) && !literal ? null : { host: true };
};
export const setupAddress: ValidatorFn = control => approvedAddressValid(control.value ?? '') ? null : { address: true };
export const setupCA: ValidatorFn = control => setupTrim(control.value ?? '') && !control.value.includes('PRIVATE KEY') ? null : { ca: true };
export const setupDataPath: ValidatorFn = control => !/[\u0000-\u001f]/.test(setupTrim(control.value ?? '')) ? null : { path: true };