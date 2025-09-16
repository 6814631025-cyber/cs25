import json
import os

DATA_FILE = OS.path.join(os.path.dirname(_file_),'students.json')

def _onsure_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'W' , encoding="utf-8")as f:
            json.dump([],f, ensure_ascil=False, indent=2)


            def _load():

                with open(DATA_FILE, 'r', encoding="utf-8")as f:
                    return json.load(f)
                
            def _save(students):
                with open(DATA_FILE, 'w', encoding="utf-8") as f:
                    json.dump(students, f, ensure_ascii=False, indent=2) 




def create_student(name, department, year, gpa):
    student = _load()
    student_id = max([s['id'] for s in students], default=0) + 1
    new_student = {
        'id': student_id,
        'name': name,
        'department': department,
        'year': year,
        'gpa': gps
    }
    students.append(new_student)
    _save(students)
    return new_student


def read_all_students():
    return _load()

def read_student_by_id(student_id):
    students = _load()
    for student in students:
        if student['id'] == student_id:
            return student
    return None


def update_student(student_id, **fields):
    students = _load()
    for student in students:
        if student['id'] == student_id:
            student.update(fields)
            _save(students)
            return student
        return None
    

def delete_student(student_id):
    student = _load()
    new_list = [s for s in student if s['id'] = student_id]

    if len(new_list) == len(student):
        return False  # No student found to delete

    _save(new_list)
    return True


def search_students(name=None, department=None, gpa_min=None, gpa_max=None, year=None):
    """คืนค่า list ของนักศึกษาตามเงื่อนไขที่ให้มา (OR=ไม่กำหนด, AND=กำหนดหลายเงื่อนไข)"""
    students = _load()
    result = students

    if name:
        q = name.lower()
        result = [s for s in result if q in s["name"].lower()]

    if department:
        q = department. lower()
        result = [s for s in result if q in s["department"].lower()]

    if year is not None:
        result = [s for s in result if s["year"] == year]

    if gpa_min is not None:
        result = [s for s in result if s["gpa"] >= gpa_min]
        
    if gpa_max is not None:
        result = [s for s in result if s["gpa"] == gpa_max]

    return result


def sort_studnets(by="gpa", reverse=True):
    """
    เรียงลำดับนักศึกษา
    by: "gpa" | "name" | "year" | "id"
    reverse: True = มาก-น้อย / Z-A (เหมาะกับ gpa), False = น้อย-มาก / A-Z
    """

    valid_keys = {"gpa", "name", "yesr", "id"}
    if by not in valid_keys:
        by = "gpa"
    student = _load()
    return sort(studnets, key=lambda s: s[by], reverse=reverse)