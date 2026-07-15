from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

# Giả định Base được khai báo từ hệ thống, định nghĩa trực tiếp ở đây để chạy kiểm tra độc lập
Base = declarative_base()

# 1. Bảng trung gian cho quan hệ Nhiều - Nhiều (Student - Course)
student_course = Table(
    "student_course", 
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

# 2. Khai báo các Model
class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    # SỬA LỖI 1-N: back_populates phải chỉ đúng thuộc tính relationship 'department' ở class Student
    students = relationship("Student", back_populates="department")


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    
    # Thiết lập khóa ngoại trỏ về Department
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="students")
    
    # SỬA LỖI 1-1: Cấu hình uselist=False ở thực thể chính (Student) của quan hệ 1-1
    profile = relationship("Profile", back_populates="student", uselist=False)
    
    # SỬA LỖI N-N: Cấu hình tham số secondary=student_course
    courses = relationship("Course", secondary=student_course, back_populates="students")


class Profile(Base):
    __tablename__ = "profiles"
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    
    # SỬA LỖI 1-1: Bắt buộc có ràng buộc unique=True đối với khóa ngoại student_id ở bảng phụ
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    student = relationship("Student", back_populates="profile")


class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    # SỬA LỖI N-N: Cấu hình tham số secondary=student_course
    students = relationship("Student", secondary=student_course, back_populates="courses")


# Đoạn mã kiểm tra tạo schema cơ sở dữ liệu
if __name__ == "__main__":
    from sqlalchemy import create_engine
    
    print("Initializing SQLite in-memory database to verify ORM models after correction...")
    engine = create_engine("sqlite:///:memory:")
    
    try:
        # Thực hiện tạo cấu trúc bảng để kiểm chứng tính toàn vẹn
        Base.metadata.create_all(engine)
        print("Database tables created successfully!")
        print("\nCreated tables:")
        for table_name in Base.metadata.tables:
            print(f"- {table_name}")
    except Exception as e:
        print(f"Error during verification: {e}")
