export interface Entry {
  id: string;
  title: string;
  category: string;
  description: string;
  level?: string;
  detail?: string;
  href?: string;
  initials?: string;
}

interface Catalogue {
  path: string;
  title: string;
  description: string;
  entries: readonly Entry[];
  layout?: 'table' | 'list';
  categoryLabel?: string;
  note?: string;
}

export const questions = [
  {
    id: 'three-dice',
    title: 'Three dice, one target',
    category: 'Probability',
    level: 'Intermediate',
    description: 'Three fair six-sided dice are rolled. How often does the total equal 10?',
    href: '/questions/three-dice/',
  },
  {
    id: 'unusual-average',
    title: 'An unusual average',
    category: 'Mental math',
    level: 'Beginner',
    description: 'The average of four numbers is 18. What happens when you add 38 to the group?',
    detail: 'The original sum is 72. Including 38 gives a total of 110 over five numbers, so the new average is 22.',
  },
  {
    id: 'two-doors',
    title: 'Two doors, one question',
    category: 'Logic',
    level: 'Intermediate',
    description: 'One guard lies and the other tells the truth. Find the safe door with one question.',
    detail: 'Ask either guard which door the other guard would say is safe. Both guards point to the unsafe door, so choose the opposite one.',
  },
  {
    id: 'auction-token',
    title: 'The uncertain token',
    category: 'Expected value',
    level: 'Intermediate',
    description: 'A token pays 24 points with probability one quarter and 8 otherwise. What is a fair price?',
    detail: 'Weight each payout by its probability. One quarter of 24 plus three quarters of 8 is 12 points.',
  },
  {
    id: 'two-traders',
    title: 'Two traders at the close',
    category: 'Probability',
    level: 'Advanced',
    description: 'Two independent orders fill with probabilities 0.4 and 0.7. Given at least one filled, find the probability both filled.',
    detail: 'Both fill with probability 0.4 × 0.7 = 0.28. At least one fills with probability 1 − (0.6 × 0.3) = 0.82. The conditional probability is 14/41, or about 34.1%.',
  },
  {
    id: 'bus-estimate',
    title: 'Estimate the campus commute',
    category: 'Estimation',
    level: 'Beginner',
    description: 'Estimate how many bus trips students take in a week at a university of 12,000.',
    detail: 'Start with students who ride, then multiply by journeys per rider. If a quarter ride twice a day on four days, the estimate is 3,000 × 8 = 24,000 trips. State each assumption so it can be challenged.',
  },
] satisfies Entry[];

const firmPrep = [
  { id: 'flow-traders', initials: 'FT', title: 'Flow Traders', category: 'Market making', description: 'A sample preparation plan covering arithmetic, number patterns, and probability.', href: '/practice/firms/flow-traders/' },
  { id: 'imc', initials: 'IM', title: 'IMC Trading', category: 'Market making', description: 'A starter plan focused on decision-making and expected value.', detail: 'Warm up with five minutes of mental arithmetic. Solve an expected-value question, then defend a bid and ask under uncertainty.' },
  { id: 'jane-street', initials: 'JS', title: 'Jane Street', category: 'Quant trading', description: 'Build a practice routine around probability and reasoning aloud.', detail: 'Solve a counting problem without a calculator. Then explain your sample space and check the result using a second method.' },
  { id: 'optiver', initials: 'OP', title: 'Optiver', category: 'Market making', description: 'Alternate speed drills with estimation and basic quoting practice.', detail: 'Run a timed arithmetic drill, review every miss, then estimate the expected value of a simple uncertain payout.' },
] satisfies Entry[];

export const catalogues: Catalogue[] = [
  {
    path: 'practice/firms', title: 'Practice by firm', description: 'Choose a firm to find a sample study plan and exercises for your next interview.',
    categoryLabel: 'Focus', entries: firmPrep,
  },
  {
    path: 'practice/roles', title: 'Role tracks', description: 'Pick a path through the skills that come up in quantitative interviews.',
    categoryLabel: 'Discipline', entries: [
      { id: 'quant-trader', title: 'Quant trader', category: 'Trading', description: 'Start with arithmetic, then work through probability and pricing decisions.', detail: '1. Run a two-minute arithmetic drill. 2. Solve a dice question and explain your counting method. 3. Price an uncertain payout and justify your spread.' },
      { id: 'quant-researcher', title: 'Quant researcher', category: 'Research', description: 'Work from conditional probability to inference and research design.', detail: '1. Practice conditioning on a smaller sample space. 2. Design a baseline model. 3. Describe a validation split that preserves ordering in time.' },
      { id: 'quant-developer', title: 'Quant developer', category: 'Engineering', description: 'Practice data structures, streaming problems, and explaining trade-offs.', detail: '1. Solve a running-sum problem. 2. Implement a bounded moving average. 3. Explain the time and space costs under a steady event stream.' },
    ],
  },
  {
    path: 'questions', title: 'Interview questions', description: 'Practice quantitative interview questions and check your reasoning against worked solutions.',
    layout: 'table', categoryLabel: 'Topic', entries: questions,
  },
  {
    path: 'courses', title: 'Courses', description: 'Study the fundamentals of probability, trading, and quantitative research in short lessons.',
    categoryLabel: 'Topic', entries: [
      { id: 'market-basics', title: 'How markets work', category: 'Trading', level: 'Beginner', description: 'Learn how quotes, orders, and fills fit together.', detail: 'Start with bid and ask prices, then compare limit and market orders. Quick check: if the best bid is 99 and the best ask is 101, the quoted spread is 2.' },
      { id: 'counting-outcomes', title: 'Counting outcomes', category: 'Probability', level: 'Beginner', description: 'Build a sample space before calculating a probability.', detail: 'List the possible outcomes of two ordered die rolls. There are 36 equally likely pairs. Of those, six are doubles, so a double has probability 1/6.' },
      { id: 'validation', title: 'Research without look-ahead', category: 'Research', level: 'Intermediate', description: 'Learn how to build and evaluate a time-ordered validation split.', detail: 'Fit the model on early observations and evaluate on later ones. Compute any preprocessing statistics using the training observations only.' },
    ],
  },
  {
    path: 'articles', title: 'Articles', description: 'Read short guides to quantitative interview skills, from fast arithmetic to thinking aloud.',
    layout: 'list', categoryLabel: 'Topic', entries: [
      { id: 'mental-math', title: 'Build a mental-math routine', category: 'Skills & practice', description: 'A short guide to improving speed while keeping your errors visible.', href: '/articles/mental-math-routine/' },
      { id: 'thinking-aloud', title: 'Think aloud without losing the thread', category: 'Interview technique', description: 'Make your assumptions and checks easy for an interviewer to follow.', detail: 'State the outcome you are counting, lay out the sample space, then pause after each major step. End by checking the result against an easy boundary case.' },
      { id: 'normalize-estimates', title: 'Find a unit that makes estimates easier', category: 'Skills & practice', description: 'Break an estimation problem into quantities you can defend.', detail: 'For an annual number, start with a daily rate you can picture. Multiply by the number of days the activity actually happens and state the plausible range.' },
    ],
  },
  {
    path: 'market-games', title: 'Market games', description: 'Explore short exercises in quoting, estimating, and managing inventory.',
    categoryLabel: 'Skill', entries: [
      { id: 'quote-a-token', title: 'Quote a token', category: 'Pricing', description: 'Set a bid and ask on a token with two possible payouts.', detail: 'The token pays 5 or 15 points with equal probability. Its fair value is 10. A practice quote of 9 bid and 11 ask centers the spread at 10.' },
      { id: 'inventory-check', title: 'Inventory check', category: 'Risk', description: 'Decide how to adjust your quote after buying several tokens.', detail: 'With a large long position, you may move both prices down to make further purchases less likely and sales more likely. Consider how much inventory risk you can take.' },
    ],
  },
  {
    path: 'trainers', title: 'Trainers', description: 'Drill the fundamentals with quick sessions and focused exercises.',
    categoryLabel: 'Skill', entries: [
      { id: 'mental-math', title: 'Mental math', category: 'Arithmetic', description: 'Choose a timer and difficulty, then answer as many arithmetic questions as you can.', href: '/trainers/mental-math/' },
      { id: 'number-patterns', title: 'Number patterns', category: 'Sequences', description: 'Try a sample exercise in separating interleaved sequences.', detail: 'Find the next term in 2, 9, 4, 12, 6, 15, … . The odd-position terms rise by 2 and the even-position terms rise by 3. The next term is 8.' },
      { id: 'probability', title: 'Probability warm-up', category: 'Probability', description: 'Practice conditioning with a short example and immediate feedback.', detail: 'A fair die is known to show an even number. The outcomes are 2, 4, and 6, all equally likely. The probability of rolling a value above 3 is therefore 2/3.' },
    ],
  },
  {
    path: 'coding', title: 'Coding practice', description: 'Work through small programming problems common to quantitative interview prep.',
    layout: 'table', categoryLabel: 'Topic', entries: [
      { id: 'rolling-midpoint', title: 'Rolling midpoint', category: 'Arrays', level: 'Beginner', description: 'Return the midpoint of each bid and ask pair in a stream of quotes.', detail: 'For each pair, return bid + (ask − bid) / 2. Preserve input order. For quotes [98, 102] and [100, 106], return [100, 103].' },
      { id: 'bounded-average', title: 'Bounded moving average', category: 'Streams', level: 'Intermediate', description: 'Maintain the mean of the most recent k trades without scanning the full stream.', detail: 'Use a queue and running sum. Push each trade and subtract the oldest value when the queue exceeds k. This gives constant work per update and O(k) memory.' },
      { id: 'first-crossing', title: 'Find the first crossing', category: 'Binary search', level: 'Intermediate', description: 'Return the first index where a sorted list of prices reaches a threshold.', detail: 'Maintain a half-open search range [left, right). If the midpoint price meets the threshold, move right to midpoint. Otherwise move left past midpoint. Return no result if left equals the length.' },
    ],
  },
  {
    path: 'assessments', title: 'Assessments', description: 'Try sample assessment formats and practice working under a time limit.',
    categoryLabel: 'Format', entries: [
      { id: 'arithmetic-check', title: 'Arithmetic speed check', category: 'Timed drill', description: 'Solve a mixed set of mental arithmetic questions in one sitting.', href: '/trainers/mental-math/' },
      { id: 'probability-screen', title: 'Probability screen', category: 'Worked example', description: 'Try a representative probability problem and compare approaches.', href: '/questions/three-dice/' },
      { id: 'sequence-screen', title: 'Sequence screen', category: 'Worked example', description: 'Look for a repeating rule between consecutive terms.', detail: 'Give yourself one minute for 3, 6, 5, 10, 9, 18, … . The rule alternates between doubling and subtracting one. The next term is 17.' },
    ],
  },
  {
    path: 'firms', title: 'Firm directory', description: 'Browse a small directory of quantitative trading firms by area of focus.',
    categoryLabel: 'Focus', entries: [
      { id: 'flow-traders', initials: 'FT', title: 'Flow Traders', category: 'Market making', description: 'A global trading firm associated with exchange-traded product liquidity.', detail: 'Exchange-traded products make a useful context for learning about liquidity, spreads, and how an instrument can track a basket of assets.' },
      { id: 'imc', initials: 'IM', title: 'IMC Trading', category: 'Market making', description: 'A technology-driven trading firm and market maker.', detail: 'Explore the relationship between automated pricing, data, and execution speed when preparing for market-making interviews.' },
      { id: 'jane-street', initials: 'JS', title: 'Jane Street', category: 'Quant trading', description: 'A quantitative trading firm active across a range of markets.', detail: 'Probability, expected value, and collaborative problem-solving are useful starting points for a quantitative trading study plan.' },
      { id: 'optiver', initials: 'OP', title: 'Optiver', category: 'Market making', description: 'A proprietary trading firm that provides liquidity in listed products.', detail: 'A good first exercise is to explain the difference between fair value and the prices at which a market maker is willing to trade.' },
    ],
  },
  {
    path: 'jobs', title: 'Jobs', description: 'Explore example job listings for different quantitative roles.',
    layout: 'table', categoryLabel: 'Role', note: 'These fictional listings illustrate the job board.',
    entries: [
      { id: 'trader-intern', title: 'Quant trader intern', category: 'Trading', level: 'Internship', description: 'Northline Markets · London', detail: 'Example responsibilities include reviewing market data, pricing simple trades, and explaining decisions in a simulated market.' },
      { id: 'research-analyst', title: 'Quant research analyst', category: 'Research', level: 'Graduate', description: 'Cedar Point Research · New York', detail: 'Example responsibilities include designing experiments, validating signals, and presenting research results.' },
      { id: 'developer-intern', title: 'Trading systems intern', category: 'Engineering', level: 'Internship', description: 'Meridian Systems · Amsterdam', detail: 'Example responsibilities include building data tools, contributing to performance tests, and diagnosing production-like problems.' },
    ],
  },
  {
    path: 'salaries', title: 'Salaries', description: 'Compare how illustrative compensation packages vary by role, location, and pay structure.',
    layout: 'table', categoryLabel: 'Role', note: 'These fictional USD figures show how to compare base pay and variable pay.',
    entries: [
      { id: 'trader-package', title: 'Graduate trader', category: 'Trading', level: '$140,000 base', description: 'New York · Example package', detail: 'Base salary: $140,000. Illustrative first-year bonus: $50,000. Total cash in this example: $190,000.' },
      { id: 'research-package', title: 'Research analyst', category: 'Research', level: '$155,000 base', description: 'Chicago · Example package', detail: 'Base salary: $155,000. Illustrative first-year bonus: $35,000. Total cash in this example: $190,000.' },
      { id: 'engineering-package', title: 'Trading systems developer', category: 'Engineering', level: '$150,000 base', description: 'New York · Example package', detail: 'Base salary: $150,000. Illustrative first-year bonus: $30,000. Total cash in this example: $180,000.' },
    ],
  },
  {
    path: 'community', title: 'Community', description: 'Explore sample study discussions and compare approaches to common problems.',
    layout: 'list', categoryLabel: 'Topic', entries: [
      { id: 'practice-routine', title: 'What does a ten-minute practice routine look like?', category: 'Study routines', description: 'Break a short session into a drill, a review, and one focused problem.', detail: 'Try two minutes of arithmetic, three minutes reviewing misses, and five minutes on a probability question. Write down one thing to repeat tomorrow.' },
      { id: 'dice-method', title: 'Two ways to count dice outcomes', category: 'Problem solving', description: 'Compare an ordered-outcomes approach and conditioning on the first roll.', href: '/questions/three-dice/' },
    ],
  },
];

export const detailLinks = [
  { href: '/practice/firms/flow-traders/', title: 'Flow Traders practice plan', description: 'Arithmetic, patterns, and probability' },
  { href: '/questions/three-dice/', title: 'Three dice, one target', description: 'Probability question and solution' },
  { href: '/articles/mental-math-routine/', title: 'Build a mental-math routine', description: 'Practice guide' },
  { href: '/trainers/mental-math/', title: 'Mental math trainer', description: 'Timed arithmetic practice' },
];
