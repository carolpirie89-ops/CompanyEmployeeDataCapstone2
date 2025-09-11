# Company Employee Dataset using only List data type
# Columns: [EmployeeID, Name, Department, Position, Salary, HireDate]

employees = [
    [101, "Alice Johnson", "HR", "Manager", 5000, "2020-03-15"],
    [102, "Bob Smith", "IT", "Developer", 4500, "2021-06-10"],
    [103, "Charlie Brown", "Finance", "Analyst", 4000, "2019-11-20"],
    [104, "Diana Prince", "Marketing", "Executive", 4200, "2022-01-05"],
    [105, "Ethan Clark", "IT", "System Administrator", 4700, "2021-09-12"]
]

def displaymenu():
        print("\nMenu:")
        print("1. Lihat data")
        print("2. Tambah data baru")
        print("3. Perbaharui data")
        print("4. Hapus data")
        print("5. Keluar dari program")

def read_menu():
    if not employees:
        print ("The data you are looking for does not exist")
    else:
        print ("Employees Data")
        for emp in employees:
            print (emp)
    
    inputid = int(input ("Masukkan ID Karyawan: "))
    for emp in employees:
        if emp[0] == inputid:
            print (emp)
        else:
            print ("The data you are looking for does not exist")

def create_menu():
    while True:
        read_menu()
        new_id = int(input("Membuat ID Karyawan Baru: "))

        for emp in employees:
            if emp[0] in employees == new_id:
                print ("Data already exist")
            else:
                new_name = (input("Membuat Nama Karyawan Baru: "))
                new_department = (input("Membuat Departemen Karyawan Baru: "))
                new_position = (input("Membuat Posisi Karyawan Baru: "))
                new_salary = (input("Membuat Gaji Karyawan Baru: "))
                new_hiredate = (input("Membuat Tanggal Bergabung Karyawan Baru: "))
                
                employees.append([new_id, new_name, new_department, new_position, new_salary, new_hiredate])
                
                createquestion = input ("Are you ready to save the data? ")
                if createquestion == "Yes":
                    print ("Data Successfully Saved")
                else:
                    print ("Back to Menu")

def update_menu():
    while True:
        read_menu()
        emp_id = int(input("Membuat ID Karyawan yang ingin diupdate: "))
        
        for emp in employees:
            if emp == emp_id:
                print (emp)
            else:
                print ("The data you are looking for does not exist")

            columntoupdate = input ("Kolom yang ingin diupdate: ")

            if columntoupdate == "Name":
                emp [1] = input ("Nama baru: ")
            elif columntoupdate == "Department":
                emp [2] = input ("Department baru: ")
            elif columntoupdate == "Position":
                emp [3] = input ("Posisi baru: ")
            elif columntoupdate == "Salary":
                emp [4] = input ("Salary update: ")
            elif columntoupdate == "Hiredate":
                emp [5] = input ("Hiredate terbaru: ")
            else:
                print ("Kolom tidak ditemukan")

            confirmation = input ("Ready to update the data?")
            if confirmation == "Yes":
                print ("Data successfully updated")
            else:
                print ("Back to Menu")

def delete_menu():
    while True:
        read_menu()
        emp_id = int(input("Membuat ID Karyawan yang ingin dihapus: "))

        deletequestion = input ("Are you sure to delete the data?")
        if emp_id in employees:
            deletequestion == "Yes"
            employees.remove(emp_id)
            print ("Data successfully deleted")
        else:
            print ("Back to Menu")
            
def mainmenu():
    while True:
        displaymenu()

        inputmenu = input ("Masukkan Nomor Menu: ")

        if inputmenu == "1":
            read_menu()
        elif inputmenu == "2":
            create_menu()
        elif inputmenu == "3":
            update_menu()
        elif inputmenu == "4":
            delete_menu()
        elif inputmenu == "5":
            print ("Keluar dari program")
        break