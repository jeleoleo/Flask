from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
import os

#################################
# db 설정
#################################
BASE_DIR = os.path.dirname(__file__)
# /Users/rubykim/Desktop/personal/OZ-coding-BE14-Flask/250924 (Day 3)/실습2

INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
# /Users/rubykim/Desktop/personal/OZ-coding-BE14-Flask/250924 (Day 3)/실습2/instance

os.makedirs(INSTANCE_DIR, exist_ok=True)

DATABASE_URL = f"sqlite:///{os.path.join(INSTANCE_DIR, "todos.db")}"
engine = create_engine(
    DATABASE_URL,
    echo=True
)
# engine = create_engine("sqlite:///instance/todos.db", echo=True)

SessionLocal = sessionmaker(bind=engine)


#################################
# 모델 정의
#################################
Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    task = Column(String, nullable=False)

    def __repr__(self):
        return f"<Todo(id={self.id}, task='{self.task}')>"

Base.metadata.create_all(bind=engine)