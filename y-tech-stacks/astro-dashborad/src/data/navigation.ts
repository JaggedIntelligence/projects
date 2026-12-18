export const navigation = [
  {
    label: '',
    items: [{ label: 'Dashboard', href: '/', icon: 'dashboard' }],
  },
  {
    label: 'Practice',
    items: [
      { label: 'Firms', href: '/practice/firms/', icon: 'building' },
      { label: 'Role tracks', href: '/practice/roles/', icon: 'route' },
    ],
  },
  {
    label: 'Library',
    items: [
      { label: 'Questions', href: '/questions/', icon: 'questions' },
      { label: 'Courses', href: '/courses/', icon: 'book' },
      { label: 'Articles', href: '/articles/', icon: 'article' },
      { label: 'Market Games', href: '/market-games/', icon: 'game' },
      { label: 'Trainers', href: '/trainers/', icon: 'calculator' },
      { label: 'Coding', href: '/coding/', icon: 'code' },
      { label: 'Assessments', href: '/assessments/', icon: 'clipboard' },
    ],
  },
  {
    label: 'Explore',
    items: [
      { label: 'Firms', href: '/firms/', icon: 'globe' },
      { label: 'Jobs', href: '/jobs/', icon: 'briefcase' },
      { label: 'Salaries', href: '/salaries/', icon: 'chart' },
      { label: 'Community', href: '/community/', icon: 'users' },
    ],
  },
] as const;
