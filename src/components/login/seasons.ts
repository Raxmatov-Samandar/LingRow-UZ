export type Season = 'autumn' | 'winter' | 'spring' | 'summer' | 'new-year';

/** Dev Panel'dagi tanlov: "auto" — joriy oyga qarab, yoki aniq manzara. */
export type LoginScene = 'auto' | Season;

export const LOGIN_SCENES: LoginScene[] = ['auto', 'spring', 'summer', 'autumn', 'winter', 'new-year'];

export function isLoginScene(v: unknown): v is LoginScene {
  return typeof v === 'string' && (LOGIN_SCENES as string[]).includes(v);
}

/** Oyga qarab fasl. Yangi yil bu yerda yo'q — uni egasi Dev Panel'dan qo'lda yoqadi. */
export function detectSeason(date: Date = new Date()): Season {
  const month = date.getMonth();
  if (month >= 2 && month <= 4) return 'spring';
  if (month >= 5 && month <= 7) return 'summer';
  if (month >= 8 && month <= 10) return 'autumn';
  return 'winter';
}

export function resolveScene(scene: LoginScene, date: Date = new Date()): Season {
  return scene === 'auto' ? detectSeason(date) : scene;
}
