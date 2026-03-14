import Link from "next/link";

export default function LandingPage() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-800 text-white">
      <header className="border-b border-slate-700/50 px-6 py-4">
        <div className="mx-auto flex max-w-6xl items-center justify-between">
          <span className="text-xl font-semibold tracking-tight">CampusConnect AI</span>
          <Link
            href="/onboarding"
            className="rounded-lg bg-amber-500 px-4 py-2 text-sm font-medium text-slate-900 hover:bg-amber-400"
          >
            Get started
          </Link>
        </div>
      </header>
      <section className="mx-auto max-w-4xl px-6 py-24 text-center">
        <h1 className="text-4xl font-bold tracking-tight sm:text-5xl">
          Discover your people and opportunities on campus
        </h1>
        <p className="mt-6 text-lg text-slate-300">
          An agentic campus discovery platform that builds an interest graph for each student,
          then proactively matches you with communities, collaborators, and opportunities.
        </p>
        <div className="mt-10 flex flex-wrap justify-center gap-4">
          <Link
            href="/onboarding"
            className="rounded-xl bg-amber-500 px-8 py-4 text-lg font-semibold text-slate-900 shadow-lg hover:bg-amber-400"
          >
            Build my profile
          </Link>
          <Link
            href="/onboarding"
            className="rounded-xl border border-slate-500 px-8 py-4 text-lg font-medium hover:bg-slate-700/50"
          >
            How it works
          </Link>
        </div>
        <ul className="mt-16 grid gap-4 text-left sm:grid-cols-3">
          <li className="rounded-xl border border-slate-600/50 bg-slate-800/30 p-6">
            <span className="font-semibold text-amber-400">1. Onboard</span>
            <p className="mt-2 text-sm text-slate-400">Share your interests, goals, and what you want to find.</p>
          </li>
          <li className="rounded-xl border border-slate-600/50 bg-slate-800/30 p-6">
            <span className="font-semibold text-amber-400">2. AI profile</span>
            <p className="mt-2 text-sm text-slate-400">We turn that into a structured interest graph and match you.</p>
          </li>
          <li className="rounded-xl border border-slate-600/50 bg-slate-800/30 p-6">
            <span className="font-semibold text-amber-400">3. Get matched</span>
            <p className="mt-2 text-sm text-slate-400">Clubs, events, collaborators, and even new micro-communities.</p>
          </li>
        </ul>
      </section>
    </main>
  );
}
