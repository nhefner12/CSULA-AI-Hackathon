"use client";

import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { getRecommendations } from "@/lib/api";
import MatchCard from "@/components/MatchCard";

type MatchItem = {
  target_type: string;
  target_id: number;
  title: string;
  snippet?: string;
  score: number;
  explanation: string;
  metadata?: Record<string, unknown>;
};

type SuggestedCommunity = {
  topic: string;
  suggested_name: string;
  member_count: number;
  member_names: string[];
  launch_text: string;
  reason: string;
};

type Recommendations = {
  communities: MatchItem[];
  collaborators: MatchItem[];
  opportunities: MatchItem[];
  suggested_community: SuggestedCommunity | null;
};

type Tab = "communities" | "collaborators" | "opportunities";

function DashboardContent() {
  const searchParams = useSearchParams();
  const userId = searchParams.get("user_id");
  const [data, setData] = useState<Recommendations | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [tab, setTab] = useState<Tab>("communities");

  useEffect(() => {
    if (!userId) {
      setLoading(false);
      return;
    }
    getRecommendations(Number(userId), true)
      .then(setData)
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, [userId]);

  const tabs: { id: Tab; label: string; items: MatchItem[] }[] = data
    ? [
        { id: "communities", label: "Communities", items: data.communities },
        { id: "collaborators", label: "Collaborators", items: data.collaborators },
        { id: "opportunities", label: "Opportunities", items: data.opportunities },
      ]
    : [];

  const currentItems = tabs.find((t) => t.id === tab)?.items ?? [];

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

      <div className="mx-auto max-w-4xl px-6 py-8">
        <h1 className="text-2xl font-bold text-slate-900">Your recommendations</h1>
        <p className="mt-1 text-slate-600">
          Matched from your interest graph by our Discovery and Matchmaking agents.
        </p>

        {loading && <p className="mt-6 text-slate-600">Loading recommendations…</p>}
        {error && (
          <div className="mt-6 rounded-lg bg-red-50 p-4 text-red-700">
            {error}
          </div>
        )}

        {!loading && data && (
          <>
            <div className="mt-6 flex gap-2 border-b border-slate-200">
              {tabs.map((t) => (
                <button
                  key={t.id}
                  onClick={() => setTab(t.id)}
                  className={`border-b-2 px-4 py-2 text-sm font-medium ${
                    tab === t.id
                      ? "border-amber-500 text-amber-700"
                      : "border-transparent text-slate-600 hover:text-slate-900"
                  }`}
                >
                  {t.label} ({t.items.length})
                </button>
              ))}
            </div>

            <div className="mt-6 space-y-4">
              {currentItems.length === 0 ? (
                <p className="text-slate-500">No matches in this category yet.</p>
              ) : (
                currentItems.map((item) => (
                  <MatchCard key={`${item.target_type}-${item.target_id}`} item={item} />
                ))
              )}
            </div>

            {data.suggested_community && (
              <div className="mt-10">
                <Link
                  href={`/community-builder?user_id=${userId}&topic=${encodeURIComponent(data.suggested_community.topic)}&name=${encodeURIComponent(data.suggested_community.suggested_name)}&members=${encodeURIComponent(data.suggested_community.member_names.join(","))}&reason=${encodeURIComponent(data.suggested_community.reason)}&launch=${encodeURIComponent(data.suggested_community.launch_text)}`}
                  className="block rounded-xl border-2 border-amber-400 bg-amber-50 p-6 hover:bg-amber-100"
                >
                  <h2 className="font-semibold text-amber-900">
                    Underserved niche detected
                  </h2>
                  <p className="mt-2 text-slate-700">
                    We found {data.suggested_community.member_count} students interested in{" "}
                    <strong>{data.suggested_community.topic}</strong>. Want to create a project
                    pod?
                  </p>
                  <p className="mt-2 text-sm text-slate-600">
                    Suggested name: {data.suggested_community.suggested_name}
                  </p>
                  <span className="mt-4 inline-block font-medium text-amber-700">
                    Create project pod →
                  </span>
                </Link>
              </div>
            )}
          </>
        )}

        {!userId && !loading && (
          <p className="mt-6 text-slate-600">
            Missing user. Start from{" "}
            <Link href="/onboarding" className="text-amber-600 underline">
              onboarding
            </Link>
            .
          </p>
        )}
      </div>
    </main>
  );
}

export default function DashboardPage() {
  return (
    <Suspense fallback={<div className="flex min-h-screen items-center justify-center">Loading…</div>}>
      <DashboardContent />
    </Suspense>
  );
}
