import tkinter as tk
import mysql.connector 

def get_data(query):
    try:
        # connection
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="seven",
            database="sqlquery",
            auth_plugin='mysql_native_password'
        )
        # get data
        cursor = connection.cursor()
        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        connection.close()
        return result
    
    except Exception as e:
        print(f"Error: {e}")
        return None

def display_data(query, title):
    result = get_data(query)
    if result is not None:
        display_window = tk.Toplevel(root)
        display_window.title(title)

        for row in result:
            label = tk.Label(display_window, text=row)
            label.pack()

def insert_data(table, data):
    try:
        # connection
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="seven",
            database="sqlquery",
            auth_plugin='mysql_native_password'
        )
        # insert data
        cursor = connection.cursor()
        
        # Replace the placeholders with actual SQL statements
        insert_query = f"INSERT INTO {table} VALUES ({', '.join(['%s']*len(data))})"
        cursor.execute(insert_query, data)
        
        connection.commit()
        cursor.close()
        connection.close()
        print("Data inserted successfully!")
    except Exception as e:
        print(f"Error: {e}")
        

def display_doctor_options():
    print("Doctor options: Search or Register")

def display_patient_options():
    print("Patient options: Search or Register")

def display_staff_options():
    print("Staff options: Search or Register")

def register_doctor():
    def save_doctor():
        # Retrieve information from entry fields
        first_name = first_name_entry.get()
        last_name = last_name_entry.get()
        phone_number = phone_entry.get()
        email = email_entry.get()
        doc_id = id_entry.get()

        # For demonstration, printing the retrieved information
        print("Saving Doctor Information:")
        print(f"First Name: {first_name}")
        print(f"Last Name: {last_name}")
        print(f"Phone Number: {phone_number}")
        print(f"Email: {email}")
        print(f"ID: {doc_id}")

        # Add database saving functionality here
        data = (int(doc_id), first_name, last_name, email, 0, phone_number, 'M', 30, '10 years experience', 'Cardiology')
        insert_data('DOCTOR', data)
    
    
    doctor_window = tk.Toplevel(root)
    doctor_window.title("Register Doctor")

    # Entry fields for registering a doctor
    first_name_label = tk.Label(doctor_window, text="First Name:")
    first_name_label.pack()
    first_name_entry = tk.Entry(doctor_window)
    first_name_entry.pack()

    last_name_label = tk.Label(doctor_window, text="Last Name:")
    last_name_label.pack()
    last_name_entry = tk.Entry(doctor_window)
    last_name_entry.pack()

    phone_label = tk.Label(doctor_window, text="Phone Number:")
    phone_label.pack()
    phone_entry = tk.Entry(doctor_window)
    phone_entry.pack()

    email_label = tk.Label(doctor_window, text="Email:")
    email_label.pack()
    email_entry = tk.Entry(doctor_window)
    email_entry.pack()

    id_label = tk.Label(doctor_window, text="ID:")
    id_label.pack()
    id_entry = tk.Entry(doctor_window)
    id_entry.pack()

    save_button = tk.Button(doctor_window, text="Save", command=save_doctor)
    save_button.pack()

def register_patient():
    def save_patient():
        # Retrieve information from entry fields
        first_name = first_name_entry.get()
        last_name = last_name_entry.get()
        phone_number = phone_entry.get()
        email = email_entry.get()
        patient_id = id_entry.get()

        # For demonstration, printing the retrieved information
        print("Saving Patient Information:")
        print(f"First Name: {first_name}")
        print(f"Last Name: {last_name}")
        print(f"Phone Number: {phone_number}")
        print(f"Email: {email}")
        print(f"ID: {patient_id}")

        # Add database saving functionality here
        data = (int(patient_id), first_name, last_name, email, phone_number, 'M', 25, 'Heart Surgery')
        insert_data('PATIENT', data)
    
    patient_window = tk.Toplevel(root)
    patient_window.title("Register Patient")

    # Entry fields for registering a patient
    first_name_label = tk.Label(patient_window, text="First Name:")
    first_name_label.pack()
    first_name_entry = tk.Entry(patient_window)
    first_name_entry.pack()

    last_name_label = tk.Label(patient_window, text="Last Name:")
    last_name_label.pack()
    last_name_entry = tk.Entry(patient_window)
    last_name_entry.pack()

    phone_label = tk.Label(patient_window, text="Phone Number:")
    phone_label.pack()
    phone_entry = tk.Entry(patient_window)
    phone_entry.pack()

    email_label = tk.Label(patient_window, text="Email:")
    email_label.pack()
    email_entry = tk.Entry(patient_window)
    email_entry.pack()

    id_label = tk.Label(patient_window, text="ID:")
    id_label.pack()
    id_entry = tk.Entry(patient_window)
    id_entry.pack()

    save_button = tk.Button(patient_window, 
                            text="Save", 
                            command=save_patient)
    save_button.pack()

def register_staff():
    def save_staff():
        # Retrieve information from entry fields
        first_name = first_name_entry.get()
        last_name = last_name_entry.get()
        phone_number = phone_entry.get()
        email = email_entry.get()
        staff_id = id_entry.get()

        # For demonstration, printing the retrieved information
        print("Saving Staff Information:")
        print(f"First Name: {first_name}")
        print(f"Last Name: {last_name}")
        print(f"Phone Number: {phone_number}")
        print(f"Email: {email}")
        print(f"ID: {staff_id}")

        # Add database saving functionality here
        data = (int(staff_id), first_name, last_name, email, phone_number, 'F', 28, 'Nursing')
        insert_data('STAFF', data)
    
    staff_window = tk.Toplevel(root)
    staff_window.title("Register Staff")

    # Entry fields for registering a staff
    first_name_label = tk.Label(staff_window, 
                                text="First Name:")
    first_name_label.pack()
    first_name_entry = tk.Entry(staff_window)
    first_name_entry.pack()

    last_name_label = tk.Label(staff_window, 
                               text="Last Name:")
    last_name_label.pack()
    last_name_entry = tk.Entry(staff_window)
    last_name_entry.pack()

    phone_label = tk.Label(staff_window, 
                           text="Phone Number:")
    phone_label.pack()
    phone_entry = tk.Entry(staff_window)
    phone_entry.pack()

    email_label = tk.Label(staff_window, 
                           text="Email:")
    email_label.pack()
    email_entry = tk.Entry(staff_window)
    email_entry.pack()

    id_label = tk.Label(staff_window, 
                        text="ID:")
    id_label.pack()
    id_entry = tk.Entry(staff_window)
    id_entry.pack()

    save_button = tk.Button(staff_window, 
                            text="Save", 
                            command=save_staff)
    save_button.pack()

def create_options_window(title, register_function, search_function, table):
    options_window = tk.Toplevel(root)
    options_window.title(title)

    id_label = tk.Label(options_window, text="Enter ID:")
    id_label.pack()
    id_entry = tk.Entry(options_window)
    id_entry.pack()

    search_button = tk.Button(options_window, text="Search by ID", 
                              command=lambda: search_function(table, id_entry.get()))
    search_button.pack()

    register_button = tk.Button(options_window, text="Register", command=register_function)
    register_button.pack()

def search_by_id(table, id_value):
    print("Searching by ID...")
    query = f"SELECT * FROM {table} WHERE {table.lower()}_id = {id_value}"
    display_data(query, f"Search Results for {table}")
    

        

root = tk.Tk()
root.title("Hospital Management System")

hospital_label = tk.Label(root, text="Hospital Name")
hospital_label.pack()

staff_button = tk.Button(root, 
                         text="Staff", 
                         command=lambda: create_options_window("Staff Options", register_staff,
                                                               search_by_id, 'STAFF'))
staff_button.pack()

patient_button = tk.Button(root, 
                           text="Patient", 
                           command=lambda: create_options_window("Patient Options", register_patient,
                                                                 search_by_id, 'PATIENT'))
patient_button.pack()

doctor_button = tk.Button(root, 
                          text="Doctor", 
                          command=lambda: create_options_window("Doctor Options", register_doctor,
                                                                search_by_id, 'DOCTOR'))
doctor_button.pack()

root.mainloop()


