from sqlalchemy import Column,Integer,Float,Text,DateTime,String,ForeignKey,VARCHAR
from sqlalchemy.orm import declarative_base,Mapped,mapped_column,relationship
from datetime import datetime
from database.database import Base



class User(Base):
    __tablename__="Users"

    id:Mapped[int]=mapped_column(Integer,primary_key=True, autoincrement=True)
    name:Mapped[str]=mapped_column(String(100))
    password:Mapped[str]=mapped_column(VARCHAR(255))
    email:Mapped[str]=mapped_column(String(100),unique=True)
    department_id:Mapped[int]=mapped_column(ForeignKey("Department.id"))
    department = relationship(
        "Department",
        back_populates="users"
    )

class Department(Base):
    __tablename__="Department"

    id:Mapped[int]=mapped_column(Integer,primary_key=True, autoincrement=True)
    Department:Mapped[str]=mapped_column(String(100))
    Pdfs:Mapped[str]=mapped_column(String(100))
    users=relationship("User",back_populates="department")