export type Difficulty = 'foundations' | 'mixed' | 'challenge';

function integer(min: number, max: number) {
  return min + Math.floor(Math.random() * (max - min + 1));
}

export function makeQuestion(difficulty: Difficulty) {
  const operation = integer(0, difficulty === 'foundations' ? 1 : 3);
  const bound = difficulty === 'challenge' ? 200 : difficulty === 'mixed' ? 60 : 30;
  const factor = difficulty === 'challenge' ? 24 : 12;

  if (operation === 0) {
    const a = integer(3, bound);
    const b = integer(2, bound);
    return { expression: `${a} + ${b}`, answer: a + b };
  }

  if (operation === 1) {
    const a = integer(6, bound);
    const b = integer(2, a);
    return { expression: `${a} − ${b}`, answer: a - b };
  }

  const a = integer(2, factor);
  const b = integer(2, difficulty === 'challenge' ? 16 : 10);
  if (operation === 2) return { expression: `${a} × ${b}`, answer: a * b };

  return { expression: `${a * b} ÷ ${b}`, answer: a };
}
