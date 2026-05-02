import csv
from app.database import SessionLocal
from app.models import Student


def load_students_from_csv(file_path: str):
    db = SessionLocal()

    try:
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)

            for row in reader:
                student = Student(
                    last_name=row[0],
                    first_name=row[1],
                    faculty=row[2],
                    course=row[3],
                    grade=int(row[4])
                )
                db.add(student)

        db.commit()

    finally:
        db.close()


def delete_students_by_ids(ids: list[int]):
    db = SessionLocal()

    try:
        db.query(Student).filter(Student.id.in_(ids)).delete(synchronize_session=False)
        db.commit()
    finally:
        db.close()