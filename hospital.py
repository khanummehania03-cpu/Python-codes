from patient import Patient
from doctor import Doctor

class Hospital:
    def __init__(self):
        self.patients = []
        self.doctors = []

# ADD PATIENT

    def add_patient(self,patient):
        for p in self.patients:
            if p.patient_id == patient.patient_id:
                print("Patient ID Already Exists !")
                return


            self.patients.append(patient)
            print("Patient Registered Successfully!")

# ADD DOCTOR

    def add_doctor(self,doctor):
        for d in self.doctors:
            if d.doctor_id == doctor.doctor_id:
                print("Doctor ID Already Exists! ")
                return
            self.doctors.append(doctor)
            print("Doctor Added Successfully!")

# SHOW PATIENT            

    def show_patient(self):
        if not self.patients:
            print("No Patient Registered. ")
            return
        for patient in self.patients:
            patient.display_patient()

# SHOW DOCTOR

    def show_doctor(self):
        if not self.doctors:
            print("No Doctors Registered.")
            return

        for doctor in self.doctors:
            doctor.display_doctor()

# BOOK APPOINTMENT

    def  book_appointment(self,patient_id,doctor_id):

         patient = None 
         doctor = None

         for p in self.patients:
             if p.patient_id == patient_id:
                 patient = p

         for d in self.doctors:
             if d.doctor_id == doctor_id:
                 doctor = d

         if patient is None:
             print("Patient ID Not Found! ")
             return

         if doctor is None:
             print("Doctor ID Not Found! ") 
             return

         if not doctor.available:
             print("Doctor is not available! ")
             return

         doctor.available = False
         patient.appointments.append(doctor_id)

         print("Appointment Booked Successfully! ") 

# CANCEL APPOINTMENT       

    def cancel_appointment(self , patient_id , doctor_id ):

        patient = None
        doctor = None

        for p in self.patients:
            if p.patient_id == patient_id:
                patient = p

        for d in self.doctors:
            if d.doctor_id == doctor_id:
                doctor = d

        if patient is None:
            print("Patient ID Not Found! ")
            return

        if doctor is None:
            print("Doctor ID Not Found! ")
            return 
        
        if doctor_id not in patient.appointments:
            print("This Appointemnet Does Not Belong To This Patient! ")
            return

        patient.appointments.remove(doctor_id)
        doctor.available = True

        print("Appoinmtment Cancelled Successfully! ")
        


                  




              

         

                
                       

                 
             
             
                      










