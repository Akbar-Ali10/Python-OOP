
class docter:
    def __init__(self,name, age, gender, weight, height, specialty, ):
        self.name = name
        self.age = age
        self.gender = gender
        self.weight = weight
        self.height = height
        self.specialty = specialty
    def problem(self):
        print(f"{self.name} is a {self.specialty} docter.")
    def treat_patient(self):
        print(f"{self.name} is treating a patient.")
    def prescribe_medication(self):
        print(f"{self.name} is prescribing medication.")
    def perform_surgery(self):
        print(f"{self.name} is performing surgery.")
    def diagnose_illness(self):
        print(f"{self.name} is diagnosing an illness.")
docter1 = docter("Dr. Smith", 30, "Male", 180, 70, "Cardiologist")
docter2 = docter("Dr. Johnson", 40,"male", 200, 72, "Neurologist")
docter3 = docter("Dr. Lee",35, "Female", 150, 65, "Pediatrician")
docter4 = docter("Dr. Brown", 50,"female", 160, 68, "Surgeon")
docter5 = docter("Dr. Davis", 45,"male", 190, 74, "Dermatologist")

docter1.problem()