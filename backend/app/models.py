
from sqlalchemy import (
    Column,
    DateTime,
    Integer,
    String,
    Date,
    ForeignKey,
    UniqueConstraint,
    Boolean,
    func
)
from .database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    roll_number = Column(String(30), unique=True, nullable=False, index=True)
    full_name = Column(String(120), nullable=False, index=True)
    email = Column(String(150), unique=True, nullable=False, index=True)
    department = Column(String(100), nullable=False)

    course_title = Column(
        String(150),
        nullable=False,
        default="",
        server_default=""
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class Attendance(Base):
    __tablename__ = "attendance"

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "attendance_date",
            name="unique_student_attendance_per_day"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(
        Integer,
        ForeignKey("students.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    attendance_date = Column(Date, nullable=False, index=True)
    status = Column(String(20), nullable=False, default="Present")
    remarks = Column(String(255), nullable=True)
    check_in_time = Column(DateTime(timezone=True), nullable=True)
    check_out_time = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
