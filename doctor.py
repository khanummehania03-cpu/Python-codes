class Doctor:
    def __init__(self, doctor_id , name ,specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.available = True

    def display_doctor(self):
        print("Doctor ID : ",self.doctor_id)
        print("Name : ",self.name)
        print("Specialization : ",self.specialization)
        print("Available : ",self.available)
        print("----------------------------------------")

         