"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { postOnboarding } from "@/lib/api";

export default function OnboardingPage() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [form, setForm] = useState({
    name: "",
    email: "",
    major: "",
    year: "",
    interests: "",
    goals: "",
    favorite_topics: "",
    what_they_want: "",
  });

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    setLoading(true);
    try {
      const data = await postOnboarding({
        name: form.name,
        email: form.email || undefined,
        major: form.major || undefined,
        year: form.year || undefined,
        interests: form.interests,
        goals: form.goals || undefined,
        favorite_topics: form.favorite_topics || undefined,
        what_they_want: form.what_they_want || undefined,
      });
      router.push(`/profile?user_id=${data.profile.user_id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-50">
      <header className="border-b border-slate-200 bg-white px-6 py-4">
        <div className="mx-auto flex max-w-6xl items-center justify-between">
          <Link href="/" className="text-lg font-semibold text-slate-900">
            CampusConnect AI
          </Link>
          <Link href="/" className="text-sm text-slate-600 hover:text-slate-900">
            Back
          </Link>
        </div>
      </header>
      <div className="mx-auto max-w-xl px-6 py-12">
        <h1 className="text-2xl font-bold text-slate-900">Build your profile</h1>
        <p className="mt-2 text-slate-600">
          Tell us your interests, goals, and what you want to find. Our AI will turn this into a structured profile and match you with the right communities and people.
        </p>
        <form onSubmit={handleSubmit} className="mt-8 space-y-6">
          <div>
            <label htmlFor="name" className="block text-sm font-medium text-slate-700">
              Name *
            </label>
            <input
              id="name"
              type="text"
              required
              value={form.name}
              onChange={(e) => setForm((f) => ({ ...f, name: e.target.value }))}
              className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
            />
          </div>
          <div>
            <label htmlFor="email" className="block text-sm font-medium text-slate-700">
              Email (optional)
            </label>
            <input
              id="email"
              type="email"
              value={form.email}
              onChange={(e) => setForm((f) => ({ ...f, email: e.target.value }))}
              className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
            />
          </div>
          <div className="grid gap-4 sm:grid-cols-2">
            <div>
              <label htmlFor="major" className="block text-sm font-medium text-slate-700">
                Major
              </label>
              <input
                id="major"
                type="text"
                value={form.major}
                onChange={(e) => setForm((f) => ({ ...f, major: e.target.value }))}
                placeholder="e.g. Computer Science"
                className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
              />
            </div>
            <div>
              <label htmlFor="year" className="block text-sm font-medium text-slate-700">
                Year
              </label>
              <input
                id="year"
                type="text"
                value={form.year}
                onChange={(e) => setForm((f) => ({ ...f, year: e.target.value }))}
                placeholder="e.g. Junior"
                className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
              />
            </div>
          </div>
          <div>
            <label htmlFor="interests" className="block text-sm font-medium text-slate-700">
              Interests (freeform) *
            </label>
            <textarea
              id="interests"
              required
              rows={3}
              value={form.interests}
              onChange={(e) => setForm((f) => ({ ...f, interests: e.target.value }))}
              placeholder="e.g. machine learning, basketball, startups, Python, hackathons"
              className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
            />
          </div>
          <div>
            <label htmlFor="goals" className="block text-sm font-medium text-slate-700">
              Goals
            </label>
            <input
              id="goals"
              type="text"
              value={form.goals}
              onChange={(e) => setForm((f) => ({ ...f, goals: e.target.value }))}
              placeholder="e.g. internship, side project, find co-founder"
              className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
            />
          </div>
          <div>
            <label htmlFor="favorite_topics" className="block text-sm font-medium text-slate-700">
              Favorite topics
            </label>
            <input
              id="favorite_topics"
              type="text"
              value={form.favorite_topics}
              onChange={(e) => setForm((f) => ({ ...f, favorite_topics: e.target.value }))}
              placeholder="e.g. AI, sports analytics, health tech"
              className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
            />
          </div>
          <div>
            <label htmlFor="what_they_want" className="block text-sm font-medium text-slate-700">
              What do you want to find?
            </label>
            <input
              id="what_they_want"
              type="text"
              value={form.what_they_want}
              onChange={(e) => setForm((f) => ({ ...f, what_they_want: e.target.value }))}
              placeholder="e.g. clubs, hackathon team, study group, research lab"
              className="mt-1 w-full rounded-lg border border-slate-300 px-4 py-2 focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
            />
          </div>
          {error && (
            <div className="rounded-lg bg-red-50 p-3 text-sm text-red-700">
              {error}
            </div>
          )}
          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-xl bg-amber-500 py-3 font-semibold text-slate-900 hover:bg-amber-400 disabled:opacity-50"
          >
            {loading ? "Building your profile…" : "Build my profile"}
          </button>
        </form>
      </div>
    </main>
  );
}
