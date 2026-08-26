from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Table 1
class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)

# Table 2
class Role(Base):
    __tablename__ = "roles"
    id = Column(Integer, primary_key=True)
    title = Column(String(50), nullable=False)

# Table 3
class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    salary = Column(Integer, nullable=False)
    dept_id = Column(Integer, ForeignKey("departments.id"))
    role_id = Column(Integer, ForeignKey("roles.id"))

# Table 4
class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True)
    name = Column(String(100))

# This creates a local file named 'company.db' in your folder
DATABASE_URL = "sqlite:///company.db"
engine = create_engine(DATABASE_URL)

def init_db():
    """Creates the tables in the database."""
    Base.metadata.create_all(engine)