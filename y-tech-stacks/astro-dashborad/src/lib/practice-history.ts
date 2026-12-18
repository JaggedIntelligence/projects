const sessionPrefix = 'quantdesk-session:';

export interface PracticeSession {
  completedAt: number;
  correct: number;
  incorrect: number;
  skipped: number;
}

export function saveSession(session: PracticeSession): boolean {
  try {
    const id = `${session.completedAt}-${Math.random().toString(36).slice(2)}`;
    localStorage.setItem(sessionPrefix + id, JSON.stringify(session));
    return true;
  } catch {
    return false;
  }
}

export function readSessions(): PracticeSession[] {
  const sessions: PracticeSession[] = [];
  try {
    for (let index = 0; index < localStorage.length; index++) {
      const key = localStorage.key(index);
      if (!key?.startsWith(sessionPrefix)) continue;

      try {
        const data = JSON.parse(localStorage.getItem(key) ?? 'null') as PracticeSession | null;
        if (data && [data.completedAt, data.correct, data.incorrect, data.skipped]
          .every((value) => Number.isSafeInteger(value) && value >= 0)) {
          sessions.push(data);
        }
      } catch {
        // Ignore records that cannot be decoded.
      }
    }
  } catch {
    return [];
  }
  return sessions.sort((a, b) => b.completedAt - a.completedAt);
}

export function accuracy({ correct, incorrect }: PracticeSession): string {
  const answered = correct + incorrect;
  return answered ? `${Math.round(correct / answered * 100)}%` : '—';
}
