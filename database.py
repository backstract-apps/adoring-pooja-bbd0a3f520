

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0051bd5e41054fbdb9ada91a3ae80e8c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5NTEyNTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MzU2LWI3MDEtNzQ1Mi1iY2JiLTYzOTA5MGU1ZTNjZSJdfSwicnciOnsibnMiOlsiMDE5ZDQzNTYtYjcwMS03NDUyLWJjYmItNjM5MDkwZTVlM2NlIl19fSwicmlkIjoiNWYzOTQ2ZDYtNjA4OC00NGFiLThiZDQtZWEwZGUwOWQ1ZDViIn0.iK1f804ibJMAkPnDRUbnzZ3lCUVoq108jgNphfByXHVBdK2GXaiwqBfTTk46fBQz7-rIsr_6FcW4CE2WPQdwCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

