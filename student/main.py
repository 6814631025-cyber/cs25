form student import (
    create_student,
    read_all_students,
    read_student_by_id,
    upsate_student,
    delete_student,
    search_students,
    sort_students
)

def menu_loop():
    whil True:
       print("\n=== Student Management (Modular) ===")
       print("1, Create")
       print("2, Read All")
       print("3, Read by ID")
       print("4, Update by ID")
       print("5, Dalete by ID")
       print("6, Exit")
       print("7, Search")
       print("8, Sort")  
       choice = input("Select Menu: ").strip()

       try:
           if choice == "1":
               name = input("ชื่อ:")
               dept = input("สาขา")
               year = float(input("ชั้นปี"))
               gpa = float(input("เกรดเฉลี่ย"))
               print("เพื่มแล้ว:"), creat_student(name,dept,year,gpa)

             
