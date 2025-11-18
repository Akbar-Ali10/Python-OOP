# Base Class
class Doctor:
    def __init__(self, name, age, gender, weight, height, specialty):
        self.__name = name         # Encapsulation: private attribute
        self.__age = age
        self.__gender = gender
        self.__weight = weight
        self.__height = height
        self.__specialty = specialty

    # Getter methods for private attributes
    def get_name(self):
        return self.__name

    def get_specialty(self):
        return self.__specialty

    # General methods
    def treat_patient(self):
        print(f"{self.__name} is treating a patient.")

    def prescribe_medication(self):
        print(f"{self.__name} is prescribing medication.")

    def diagnose_illness(self):
        print(f"{self.__name} is diagnosing an illness.")

    def info(self):
        print(f"Doctor: {self.__name}, Specialty: {self.__specialty}, Age: {self.__age}")


# Child Classes (Inheritance)
class Surgeon(Doctor):
    def perform_surgery(self):
        print(f"{self.get_name()} is performing surgery.")


class Pediatrician(Doctor):
    def treat_child(self):
        print(f"{self.get_name()} is treating a child patient.")


class Cardiologist(Doctor):
    def check_heart(self):
        print(f"{self.get_name()} is checking the heart.")


# Polymorphism Example
def doctor_action(doctor_obj):
    doctor_obj.treat_patient()


# Creating Objects
doc1 = Surgeon("Dr. Brown", 50, "Female", 160, 68, "Surgeon")
doc2 = Pediatrician("Dr. Lee", 35, "Female", 150, 65, "Pediatrician")
doc3 = Cardiologist("Dr. Smith", 30, "Male", 180, 70, "Cardiologist")
doc4 = Doctor("Dr. Davis", 45, "Male", 190, 74, "Dermatologist")

# Calling Methods
doc1.info()
doc1.perform_surgery()
doc2.treat_child()
doc3.check_heart()
doc4.treat_patient()

# Polymorphism demonstration
doctors = [doc1, doc2, doc3, doc4]
for d in doctors:
    doctor_action(d)
