class PatientAgent:
    def __init__(self):
        self.records = {}

    def handle_query(self, query):
        query_lower = query.lower()
        if "emergency" in query_lower or "severe" in query_lower:
            return "Escalate"
        elif "appointment" in query_lower:
            return "Check_Appointment"
        elif "medicine" in query_lower:
            return "Medicine_Query"
        else:
            return "Resolved"

    def add_medical_record(self, patient_name, record):
        self.records[patient_name] = self.records.get(patient_name, [])
        self.records[patient_name].append(record)

    def get_medical_history(self, patient_name):
        return self.records.get(patient_name, "No medical history found")


class AppointmentAgent:
    def __init__(self):
        self.appointments = {}

    def book_appointment(self, patient_name, doctor):
        self.appointments[patient_name] = doctor
        return f"Appointment booked with Dr. {doctor}"

    def check_appointment(self, patient_name):
        return self.appointments.get(patient_name, "No appointment found")


class DoctorAgent:
    def handle_case(self, case):
        print("\n[Doctor Agent Activated]")
        print("Medical case:", case)
        if case == "Critical emergency":
            print("Doctor escalating case to hospital admin...")
            return "Escalate_Admin"
        else:
            print("Doctor handled the medical case.")
            return "Resolved"


class NurseAgent:
    def monitor_patient(self, patient_name, condition):
        print(f"\n[Nurse Monitoring] {patient_name}'s condition: {condition}")
        if condition.lower() in ["critical", "unstable"]:
            print("Nurse alerts Doctor due to critical condition")
            return "Escalate_Doctor"
        else:
            print("Patient condition stable")
            return "Stable"


class PharmacyAgent:
    def __init__(self):
        self.medicine_stock = {"Paracetamol": 50, "Ibuprofen": 30, "Antibiotic": 20}

    def check_medicine(self, medicine):
        stock = self.medicine_stock.get(medicine, 0)
        if stock > 0:
            return f"{medicine} is available. Stock: {stock}"
        else:
            return f"{medicine} is out of stock"


class AdminAgent:
    def intervene(self, issue):
        print("\n[Hospital Admin Intervention Required]")
        print("Admin handling issue:", issue)
        print("Admin has taken necessary action\n")


def main():
    print("===================================")
    print("SMART HOSPITAL MULTI-AGENT SYSTEM")
    print("===================================")

    # Initialize agents
    patient_agent = PatientAgent()
    appointment_agent = AppointmentAgent()
    doctor_agent = DoctorAgent()
    nurse_agent = NurseAgent()
    pharmacy_agent = PharmacyAgent()
    admin_agent = AdminAgent()

    # Step 1: Get patient details
    patient_name = input("\nEnter patient name: ")

    # Step 2: Patient query handling
    print("\n--- Patient Query Handling ---")
    query = input(f"{patient_name}, enter your query: ")
    response = patient_agent.handle_query(query)

    if response == "Escalate":
        doctor_response = doctor_agent.handle_case("Critical emergency")
        if doctor_response == "Escalate_Admin":
            admin_agent.intervene("Emergency medical case")
    elif response == "Medicine_Query":
        medicine = input("Enter medicine name to check availability: ")
        print(pharmacy_agent.check_medicine(medicine))
    elif response == "Check_Appointment":
        print(appointment_agent.check_appointment(patient_name))
    else:
        print("Patient Agent Response:", response)

    # Step 3: Nurse monitors the patient
    condition = input(f"\n{patient_name}, enter your current condition (stable/critical/unstable): ")
    nurse_status = nurse_agent.monitor_patient(patient_name, condition)
    if nurse_status == "Escalate_Doctor":
        doctor_agent.handle_case("Critical emergency")

    # Step 4: Appointment booking
    print("\n--- Appointment Booking ---")
    doctor = input(f"{patient_name}, enter doctor name for appointment: ")
    booking = appointment_agent.book_appointment(patient_name, doctor)
    print(booking)

    # Step 5: Add medical record
    record = input(f"\n{patient_name}, enter a medical record to save: ")
    patient_agent.add_medical_record(patient_name, record)
    print("Medical History:", patient_agent.get_medical_history(patient_name))


if __name__ == "__main__":
    main()