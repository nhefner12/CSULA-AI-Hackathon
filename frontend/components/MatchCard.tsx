type MatchItem = {
  target_type: string;
  target_id: number;
  title: string;
  snippet?: string;
  score: number;
  explanation: string;
  metadata?: Record<string, unknown>;
};

export default function MatchCard({ item }: { item: MatchItem }) {
  const typeLabel =
    item.target_type === "club"
      ? "Community"
      : item.target_type === "event"
        ? "Event"
        : item.target_type === "project"
          ? "Project"
          : "Collaborator";

  return (
    <article className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm transition hover:shadow-md">
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0 flex-1">
          <span className="inline-block rounded bg-slate-100 px-2 py-0.5 text-xs font-medium text-slate-600">
            {typeLabel}
          </span>
          <h3 className="mt-2 font-semibold text-slate-900">{item.title}</h3>
          {item.snippet && (
            <p className="mt-1 line-clamp-2 text-sm text-slate-600">{item.snippet}</p>
          )}
          <p className="mt-3 text-sm text-amber-800">
            <span className="font-medium">Why matched:</span> {item.explanation}
          </p>
        </div>
        <div className="flex-shrink-0 rounded-lg bg-amber-100 px-3 py-1.5 text-sm font-bold text-amber-800">
          {Math.round(item.score)}%
        </div>
      </div>
    </article>
  );
}
