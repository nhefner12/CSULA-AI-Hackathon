"""Seed database with mock clubs, events, projects, and sample users."""
import asyncio
import json
import os
import sys
from datetime import date, timedelta

# Add parent to path so we can import from backend
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import async_sessionmaker

# Import after path is set
from config import settings
from models.database import Base
from models.user import User, UserInterest, UserEmbedding
from models.club import Club
from models.event import Event
from models.project import Project
from models.community import Community
from services.embeddings import embed_text, embedding_to_json


async def seed():
    database_url = settings.database_url
    if database_url.startswith("postgresql://"):
        database_url = database_url.replace("postgresql://", "postgresql+asyncpg://", 1)

    engine = create_async_engine(database_url, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    clubs_data = [
        {
            "name": "Sports Analytics Club",
            "description": "Apply data science and machine learning to sports. We use Python, stats, and basketball/soccer data. Great for ML enthusiasts and sports fans.",
            "category": "STEM",
            "meeting_times": "Tuesdays 6pm",
            "contact_info": "sports-analytics@campus.edu",
        },
        {
            "name": "AI & ML Society",
            "description": "Machine learning, deep learning, and AI research. Hackathons, paper reading, and project teams. All skill levels welcome.",
            "category": "STEM",
            "meeting_times": "Wednesdays 5pm",
            "contact_info": "aiml@campus.edu",
        },
        {
            "name": "Entrepreneurship Club",
            "description": "Startups, pitch competitions, and networking. Build side projects and find co-founders. We host startup fairs and mentor sessions.",
            "category": "Business",
            "meeting_times": "Mondays 7pm",
            "contact_info": "entrepreneur@campus.edu",
        },
        {
            "name": "Data Science Club",
            "description": "Data visualization, Python, SQL, and analytics. Work on real datasets and portfolio projects. Prep for data roles.",
            "category": "STEM",
            "meeting_times": "Thursdays 6pm",
            "contact_info": "datascience@campus.edu",
        },
        {
            "name": "Healthcare Tech Group",
            "description": "Intersection of healthcare and technology. Medical AI, health apps, and health informatics. Collaborate with pre-med and CS students.",
            "category": "STEM",
            "meeting_times": "Fridays 4pm",
            "contact_info": "healthtech@campus.edu",
        },
    ]

    events_data = [
        {
            "title": "Hackathon 2025",
            "description": "24-hour hackathon. Build apps with AI, web, or mobile. Prizes, mentors, and free food. All majors welcome.",
            "date": date.today() + timedelta(days=14),
            "location": "Engineering Building",
            "host_org": "AI & ML Society",
        },
        {
            "title": "Startup Pitch Night",
            "description": "Pitch your idea in 3 minutes. Get feedback from founders and VCs. Great for entrepreneurship and side project folks.",
            "date": date.today() + timedelta(days=7),
            "location": "Business Hall",
            "host_org": "Entrepreneurship Club",
        },
        {
            "title": "Sports Analytics Workshop",
            "description": "Hands-on workshop: Python, pandas, and basketball stats. No prior experience required.",
            "date": date.today() + timedelta(days=3),
            "location": "CS Lab 101",
            "host_org": "Sports Analytics Club",
        },
        {
            "title": "AI + Healthcare Panel",
            "description": "Panel on AI in medicine: researchers and industry. Networking for anyone interested in health tech.",
            "date": date.today() + timedelta(days=21),
            "location": "Medical Center Auditorium",
            "host_org": "Healthcare Tech Group",
        },
    ]

    projects_data = [
        {
            "title": "Basketball shot predictor",
            "description": "ML project using play-by-play data to predict shot outcomes. Python, scikit-learn. Looking for 1–2 collaborators.",
            "required_skills": "Python, ML basics",
        },
        {
            "title": "Campus event app",
            "description": "Mobile app to discover campus events and clubs. React Native or Flutter. Need designer and backend dev.",
            "required_skills": "React/Flutter, Node or Python",
        },
        {
            "title": "Health symptom checker (AI)",
            "description": "Simple NLP-based symptom triage for students. Educational project. Looking for someone with healthcare interest.",
            "required_skills": "Python, interest in healthcare AI",
        },
    ]

    async with async_session() as session:
        # Seed clubs with embeddings
        for c in clubs_data:
            club = Club(
                name=c["name"],
                description=c["description"],
                category=c["category"],
                meeting_times=c["meeting_times"],
                contact_info=c["contact_info"],
            )
            session.add(club)
            await session.flush()
            text_to_embed = f"{c['name']} {c['description']} {c['category']}"
            try:
                emb = await embed_text(text_to_embed)
                club.embedding = embedding_to_json(emb)
            except Exception:
                club.embedding = None
        await session.commit()

        # Seed events with embeddings
        for e in events_data:
            event = Event(
                title=e["title"],
                description=e["description"],
                date=e["date"],
                location=e["location"],
                host_org=e["host_org"],
            )
            session.add(event)
            await session.flush()
            text_to_embed = f"{e['title']} {e['description']}"
            try:
                emb = await embed_text(text_to_embed)
                event.embedding = embedding_to_json(emb)
            except Exception:
                event.embedding = None
        await session.commit()

        # Seed projects (no owner for seed)
        for p in projects_data:
            proj = Project(
                title=p["title"],
                description=p["description"],
                required_skills=p["required_skills"],
                owner_user_id=None,
            )
            session.add(proj)
            await session.flush()
            text_to_embed = f"{p['title']} {p['description']} {p['required_skills']}"
            try:
                emb = await embed_text(text_to_embed)
                proj.embedding = embedding_to_json(emb)
            except Exception:
                proj.embedding = None
        await session.commit()

        # Seed 3 sample users (for collaborator matching and community builder demo)
        users_data = [
            {
                "name": "Jordan Lee",
                "email": "jordan@campus.edu",
                "major": "Computer Science",
                "year": "Junior",
                "bio": "Into ML and sports. Building a basketball analytics side project. Looking for hackathon teammates.",
                "goals": "Internship in ML, side project, networking",
                "interests": [
                    ("machine learning", 0.95),
                    ("basketball", 0.9),
                    ("Python", 0.9),
                    ("sports analytics", 0.85),
                    ("hackathons", 0.8),
                ],
                "profile_summary": "CS junior interested in machine learning, sports analytics, basketball, Python. Goals: ML internship, side project, networking. Builder and researcher.",
            },
            {
                "name": "Sam Chen",
                "email": "sam@campus.edu",
                "major": "Data Science",
                "year": "Senior",
                "bio": "Data science and startups. Want to find a co-founder and work on a health tech idea.",
                "goals": "Startup, co-founder, health tech",
                "interests": [
                    ("entrepreneurship", 0.95),
                    ("data science", 0.9),
                    ("healthcare", 0.85),
                    ("Python", 0.85),
                    ("startups", 0.9),
                ],
                "profile_summary": "Data science senior. Entrepreneurship, startups, healthcare tech. Looking for co-founder and health tech projects. Builder.",
            },
            {
                "name": "Alex Rivera",
                "email": "alex@campus.edu",
                "major": "Computer Science",
                "year": "Sophomore",
                "bio": "AI and healthcare. Pre-med track but love coding. Want to work on medical AI projects.",
                "goals": "Research, medical AI, collaboration",
                "interests": [
                    ("AI", 0.95),
                    ("healthcare", 0.9),
                    ("medical AI", 0.9),
                    ("Python", 0.8),
                    ("research", 0.85),
                ],
                "profile_summary": "CS sophomore, pre-med. AI and healthcare, medical AI, research. Wants to collaborate on health tech projects. Researcher.",
            },
        ]

        for u in users_data:
            user = User(
                name=u["name"],
                email=u["email"],
                major=u["major"],
                year=u["year"],
                bio=u["bio"],
                goals=u["goals"],
            )
            session.add(user)
            await session.flush()
            for tag, score in u["interests"]:
                session.add(UserInterest(user_id=user.id, tag=tag, confidence_score=score))
            try:
                emb = await embed_text(u["profile_summary"])
                session.add(
                    UserEmbedding(
                        user_id=user.id,
                        profile_summary=u["profile_summary"],
                        embedding=embedding_to_json(emb),
                    )
                )
            except Exception:
                pass
        await session.commit()

    print("Seed complete: clubs, events, projects, and 3 sample users.")
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed())
