from patient import Patient
from doctor import Doctor
from hospital import Hospital

hospital = Hospital()


while True:
    print("\n====== Hospital Appointment Management System ======")
    print(" 1. Register Patient ")
    print(" 2. Add Doctor ")
    print(" 3. Show Patients ")
    print(" 4. Show Doctors ")
    print(" 5. Book Appointment ")
    print(" 6. Cancel Appointment ")
    print(" 7. Exit ")

    choice = input("Enter Your Choice: ")

    if choice =="1":
        patient_id = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")
        age = int(input("Enter Patient Age: "))

        patient = Patient(patient_id , name , age)
        hospital.add_patient(patient)
    
    elif choice == "2":
           doctor_id = int(input("Enter Doctor ID: "))
           name = input("Enter Doctor Name: ")
           specialization=input("Enter Specialization: ")

           doctor = Doctor(doctor_id,name,specialization)
           hospital.add_doctor(doctor)
   
    elif choice == "3":
         hospital.show_patient()

    elif choice == "4":
         hospital.show_doctor()

    elif choice == "5":
         patient_id = int(input("Enter Patient ID: "))
         doctor_id = int(input("Enter Doctor ID: "))

         hospital.book_appointment(patient_id, doctor_id)

    elif  choice == "6":
         patient_id = int(input("Enter Patient ID: "))
         doctor_id = int(input("Enter Doctor ID: "))

         hospital.cancel_appointment(patient_id,doctor_id)

    elif choice == "7":
        print("Thank You For Using Hospital Management System .")
        break
    else:   
          print("Invalid Choice! Please Try Again.")
            
     
     
 
              




