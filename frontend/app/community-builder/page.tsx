"use client";

import { useSearchParams } from "next/navigation";
import { Suspense, useState } from "react";
import Link from "next/link";

function CommunityBuilderContent() {
  const searchParams = useSearchParams();
  const userId = searchParams.get("user_id");
  const topic = searchParams.get("topic") ?? "this niche";
  const name = searchParams.get("name") ?? "New project pod";
  const membersParam = searchParams.get("members");
  const reason = searchParams.get("reason") ?? "Shared interests with no dedicated club yet.";
  const launchText = searchParams.get("launch") ?? "Join others with similar interests.";
  const [created, setCreated] = useState(false);

  const memberNames = membersParam ? membersParam.split(",").filter(Boolean) : [];

  return (
    <main className="min-h-screen bg-slate-50">
      <header className="border-b border-slate-200 bg-white px-6 py-4">
        <div className="mx-auto flex max-w-6xl items-center justify-between">
          <Link href="/" className="text-lg font-semibold text-slate-900">
            CampusConnect AI
          </Link>
          <Link href={userId ? `/dashboard?user_id=${userId}` : "/"} className="text-sm text-slate-600 hover:text-slate-900">
            Back to dashboard
          </Link>
        </div>
      </header>

      <div className="mx-auto max-w-2xl px-6 py-12">
        <h1 className="text-2xl font-bold text-slate-900">Community Builder</h1>
        <p className="mt-2 text-slate-600">
          Our Community Builder Agent detected an underserved interest cluster. Here’s the suggested micro-community.
        </p>

        <div className="mt-8 rounded-xl border-2 border-amber-200 bg-amber-50/50 p-6">
          <h2 className="font-semibold text-amber-900">Underserved niche detected</h2>
          <p className="mt-2 text-slate-700">
            <strong>Topic:</strong> {decodeURIComponent(topic)}
          </p>
          <p className="mt-2 text-slate-700">
            <strong>Suggested name:</strong> {decodeURIComponent(name)}
          </p>
          <p className="mt-2 text-sm text-slate-600">
            <strong>Why:</strong> {decodeURIComponent(reason)}
          </p>
          <p className="mt-3 text-slate-700">
            {decodeURIComponent(launchText)}
          </p>
          {memberNames.length > 0 && (
            <p className="mt-3 text-sm text-slate-600">
              <strong>Potential members ({memberNames.length}):</strong> {memberNames.map((m) => decodeURIComponent(m)).join(", ")}
            </p>
          )}
        </div>

        {!created ? (
          <div className="mt-8">
            <button
              onClick={() => setCreated(true)}
              className="rounded-xl bg-amber-500 px-6 py-3 font-semibold text-slate-900 hover:bg-amber-400"
            >
              Create project pod
            </button>
          </div>
        ) : (
          <div className="mt-8 rounded-xl border border-green-200 bg-green-50 p-6">
            <p className="font-medium text-green-800">Project pod created.</p>
            <p className="mt-1 text-sm text-green-700">
              In a full implementation, we’d create the group and notify the suggested members.
            </p>
            <Link
              href={userId ? `/dashboard?user_id=${userId}` : "/"}
              className="mt-4 inline-block text-sm font-medium text-amber-700 hover:underline"
            >
              Back to dashboard
            </Link>
          </div>
        )}
      </div>
    </main>
  );
}

export default function CommunityBuilderPage() {
  return (
    <Suspense fallback={<div className="flex min-h-screen items-center justify-center">Loading…</div>}>
      <CommunityBuilderContent />
    </Suspense>
  );
}
