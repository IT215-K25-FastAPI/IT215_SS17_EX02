from sqlalchemy import Column, Integer, String, Date, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

patient_medication = Table(
    "patient_medication",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey("patients.id"), primary_key=True),
    Column("medication_id", Integer, ForeignKey("medications.id"), primary_key=True),
)


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    specialty = Column(String(100), nullable=False)

    patients = relationship("Patient", back_populates="doctor")

    def __repr__(self):
        return (
            f"<Doctor(id={self.id}, name='{self.name}', specialty='{self.specialty}')>"
        )


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    patient_code = Column(String(50), unique=True, nullable=False)

    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)

    doctor = relationship("Doctor", back_populates="patients")

    insurance = relationship("Insurance", back_populates="patient", uselist=False)

    medications = relationship(
        "Medication", secondary=patient_medication, back_populates="patients"
    )

    def __repr__(self):
        return f"<Patient(id={self.id}, patient_code='{self.patient_code}')>"


class Insurance(Base):
    __tablename__ = "insurances"

    id = Column(Integer, primary_key=True)
    insurance_number = Column(String(50), nullable=False)
    expiry_date = Column(Date, nullable=False)

    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True, nullable=False)

    patient = relationship("Patient", back_populates="insurance")

    def __repr__(self):
        return f"<Insurance(id={self.id}, insurance_number='{self.insurance_number}')>"


class Medication(Base):
    __tablename__ = "medications"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    patients = relationship(
        "Patient", secondary=patient_medication, back_populates="medications"
    )

    def __repr__(self):
        return f"<Medication(id={self.id}, name='{self.name}')>"


if __name__ == "__main__":
    from sqlalchemy import create_engine

    DATABASE_URL = (
        "mysql+pymysql://root:123456@localhost:3306/hospital_ehr?charset=utf8mb4"
    )

    try:
        engine = create_engine(DATABASE_URL, echo=True)
        print("Đang kết nối đến MySQL và tạo bảng...")

        Base.metadata.create_all(engine)
        print(
            "Tạo bảng thành công! Mô hình đã giải quyết triệt để các Current Anomaly."
        )

    except Exception as e:
        print(f"Lỗi kết nối hoặc tạo bảng: {e}")
