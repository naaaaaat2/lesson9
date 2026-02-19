import pytest
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "postgresql://myuser:mypassword@localhost:5432/mydatabase"


Base = declarative_base()


class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)


# Настройка подключения и сессии
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)


@pytest.fixture(scope='function')
def session():
    session = Session()
    yield session
    session.rollback()
    session.close()


def test_add_student(session):
    student = Student(name="Test Student")
    session.add(student)
    session.commit()
    assert student.id is not None
    # Очистка
    session.delete(student)
    session.commit()


def test_update_student(session):
    student = Student(name="Old Name")
    session.add(student)
    session.commit()

    student.name = "New Name"
    session.commit()

    updated_student = session.query(Student).filter_by(id=student.id).one()
    assert updated_student.name == "New Name"

    # Очистка
    session.delete(student)
    session.commit()


def test_delete_student(session):
    student = Student(name="To be deleted")
    session.add(student)
    session.commit()

    session.delete(student)
    session.commit()

    deleted = session.query(Student).filter_by(id=student.id).first()
    assert deleted is None
