from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Cấu hình kết nối MySQL
DATABASE_URL = "mysql+pymysql://username:password@localhost:3306/mydatabase"

# Tạo engine kết nối
engine = create_engine(DATABASE_URL, echo=True)

# Tạo session (phiên làm việc với DB)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class để định nghĩa các model (User, Product, ...)
Base = declarative_base()
