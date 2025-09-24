from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Base 클래스 정의
Base = declarative_base()

# 2. 테이블: User 모델 정의
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    # def __str__(self): # 출력, 프린트용 str(), print()
    # repr: 옵션이지만 많이들 사용하는 친구    
    def __repr__(self): # 디버깅, 객체 프린트 예쁘게 하는 용도  # <__main__.User object at 0x102927770> -> <User(id=1, name='한율')>
        return f"<User(id={self.id}, name='{self.name}')>"

# 3. 데이터베이스 연결 (SQLite 사용)
engine = create_engine("sqlite:///users.db", echo=True)

# 4. 테이블 생성
Base.metadata.create_all(bind=engine)

# 5. session 준비
SessionLocal = sessionmaker(bind=engine)

# 단일 데이터 핸들링
def run_single():
    """데이터베이스 실제 핸들링 코드"""
    db = SessionLocal()

    # create
    new_user = User(name="OZ")
    db.add(new_user)
    db.commit()

    # read
    # users = db.query(User).all() # 여러 유저 한번에 조회
    user = db.query(User).first() # 단일 유저 조회
    print("유저 조회 완료:", user)


    # update
    user.name = "한율"
    db.commit()

    # 변경 확인 read
    modified_user = db.query(User).first() # 단일 유저 조회
    print("유저 수정 조회 완료:", modified_user)


    # delete
    db.delete(modified_user)
    db.commit()

    db.close()

# 복수 데이터 핸들링
def run_bulk():
    db = SessionLocal()

    #### create
    new_users = [User(name="OZ_한율"), User(name="OZ_조교"), User(name="ZO_천재")]
    db.add_all(new_users)
    db.commit()

    ##### read
    users = db.query(User).all() # 여러 유저 한번에 조회
    for user in users:
        print(user)
    
    # 조건 조회
    oz_user = db.query(User).filter(User.name == "OZ_한율").first()
    # print("한율님 찾기:", oz_user)
    
    # 패턴 검색
    oz_users = db.query(User).filter(User.name.like("OZ_%")).all()
    # print("OZ포함된 이름 찾기:", oz_users)

    ##### update
    # for u in oz_users:
    #     u.name = u.name + "_NEW"
    # db.commit()
    
    ##### delete
    # 전체 삭제
    # db.query(User).delete()

    # 특정 삭제
    for u in oz_users:
        db.delete(u)
    db.commit()
    print("삭제완료")

    db.close()

if __name__ == "__main__":
    # run_single()
    run_bulk()
