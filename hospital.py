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
        self.records.setdefault(patient_name, []).append(record)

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
        if case == "Critical emergency":
            return "Escalate_Admin"
        else:
            return "Resolved"


class NurseAgent:
    def monitor_patient(self, condition):
        if condition.lower() in ["critical", "unstable"]:
            return "Escalate_Doctor"
        else:
            return "Stable"


class PharmacyAgent:
    def __init__(self):
        self.medicine_stock = {"Paracetamol": 50, "Ibuprofen": 30, "Antibiotic": 20}

    def check_medicine(self, medicine):
        stock = self.medicine_stock.get(medicine, 0)
        if stock > 0:
            return f"{medicine} available (Stock: {stock})"
        else:
            return f"{medicine} out of stock"


class AdminAgent:
    def intervene(self, issue):
        return f"Admin intervened for: {issue}"