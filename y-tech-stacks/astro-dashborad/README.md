# QuantDesk

QuantDesk is an Astro prototype for quantitative interview practice. The guest dashboard links to sample pages for firm prep, role tracks, interview questions, courses, articles, market games, trainers, coding, assessments, firms, jobs, salaries, and community.

## Install

The locked Astro version requires Node.js 22.23.4 or newer and npm 9.6.5 or newer. From the project directory, install the dependencies from the lockfile.

```sh
npm ci
```

## Run locally

Start the Astro development server.

```sh
npm run dev
```

Open the [local dashboard](http://localhost:4321/). Press `Ctrl+C` in the terminal to stop the server.

## Build and preview

Check types, generate the static site in `dist/`, and preview the production build.

```sh
npm run check
npm run build
npm run preview
```

## Project structure

Sidebar links live in `src/data/navigation.ts`. Edit the sample catalogues in `src/data/catalog.ts` and the detail routes in `src/pages/`. The mental-math trainer generates questions in the browser. Completed sessions and display preferences are stored in the browser.
