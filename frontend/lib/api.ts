const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export async function postOnboarding(body: {
  name: string;
  email?: string;
  major?: string;
  year?: string;
  interests: string;
  goals?: string;
  favorite_topics?: string;
  what_they_want?: string;
}) {
  const res = await fetch(`${API_BASE}/onboarding`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    const err = await res.text();
    throw new Error(err || "Onboarding failed");
  }
  return res.json();
}

export async function getProfile(userId: number) {
  const res = await fetch(`${API_BASE}/profile/${userId}`);
  if (!res.ok) {
    const err = await res.text();
    throw new Error(err || "Profile not found");
  }
  return res.json();
}

export async function getRecommendations(userId: number, includeCommunity = true) {
  const url = `${API_BASE}/recommendations/${userId}?include_community_suggestion=${includeCommunity}`;
  const res = await fetch(url);
  if (!res.ok) {
    const err = await res.text();
    throw new Error(err || "Recommendations failed");
  }
  return res.json();
}
