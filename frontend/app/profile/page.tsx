"use client";

import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { getProfile } from "@/lib/api";

type Profile = {
  user_id: number;
  name: string;
  interests: { tag: string; confidence_score: number }[];
  goals?: string;
  collaboration_style?: string;
  profile_summary?: string;
};

function ProfileContent() {
  const searchParams = useSearchParams();
  const userId = searchParams.get("user_id");
  const [profile, setProfile] = useState<Profile | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!userId) {
      setLoading(false);
      return;
    }
    getProfile(Number(userId))
      .then(setProfile)
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, [userId]);

  return (
    <main className="min-h-screen bg-slate-50">
      <header className="border-b border-slate-200 bg-white px-6 py-4">
        <div className="mx-auto flex max-w-6xl items-center justify-between">
          <Link href="/" className="text-lg font-semibold text-slate-900">
            CampusConnect AI
          </Link>
          <Link href="/" className="text-sm text-slate-600 hover:text-slate-900">
            Home
          </Link>
        </div>
      </header>
      <div className="mx-auto max-w-2xl px-6 py-12">
          {loading && <p className="text-slate-600">Loading profile…</p>}
          {error && <p className="text-red-600">{error}</p>}
          {!loading && !profile && !error && userId && (
            <div className="rounded-xl border border-slate-200 bg-white p-8 shadow-sm">
              <h1 className="text-xl font-bold text-slate-900">Profile created</h1>
              <p className="mt-2 text-slate-600">
                Your profile has been saved. View your personalized recommendations.
              </p>
              <Link
                href={`/dashboard?user_id=${userId}`}
                className="mt-6 inline-block rounded-xl bg-amber-500 px-6 py-3 font-semibold text-slate-900 hover:bg-amber-400"
              >
                See my recommendations
              </Link>
            </div>
          )}
          {!loading && profile && (
            <>
              <h1 className="text-2xl font-bold text-slate-900">Your AI-generated profile</h1>
              <p className="mt-2 text-slate-600">
                We extracted structure from your freeform input. This powers your matches.
              </p>
              <div className="mt-8 space-y-6">
                <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
                  <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                    Interest tags
                  </h2>
                  <div className="mt-3 flex flex-wrap gap-2">
                    {profile.interests.map((i) => (
                      <span
                        key={i.tag}
                        className="rounded-full bg-amber-100 px-3 py-1 text-sm font-medium text-amber-800"
                      >
                        {i.tag}
                        {i.confidence_score < 1 && (
                          <span className="ml-1 text-amber-600">
                            {Math.round(i.confidence_score * 100)}%
                          </span>
                        )}
                      </span>
                    ))}
                  </div>
                </div>
                {profile.goals && (
                  <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
                    <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                      Goals
                    </h2>
                    <p className="mt-2 text-slate-700">{profile.goals}</p>
                  </div>
                )}
                {profile.collaboration_style && (
                  <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
                    <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                      Collaboration style
                    </h2>
                    <p className="mt-2 text-slate-700">{profile.collaboration_style}</p>
                  </div>
                )}
                {profile.profile_summary && (
                  <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
                    <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                      Profile summary (for matching)
                    </h2>
                    <p className="mt-2 text-slate-700">{profile.profile_summary}</p>
                  </div>
                )}
                <Link
                  href={`/dashboard?user_id=${profile.user_id}`}
                  className="inline-block rounded-xl bg-amber-500 px-6 py-3 font-semibold text-slate-900 hover:bg-amber-400"
                >
                  See my recommendations
                </Link>
              </div>
            </>
          )}
          {!userId && !loading && (
            <p className="text-slate-600">Missing user. Start from <Link href="/onboarding" className="text-amber-600 underline">onboarding</Link>.</p>
          )}
        </div>
    </main>
  );
}

export default function ProfilePage() {
  return (
    <Suspense fallback={<div className="flex min-h-screen items-center justify-center">Loading…</div>}>
      <ProfileContent />
    </Suspense>
  );
}
