
class StudentAgent:
    def handle_query(self, query):
        # basic-handle, complex-escalate
        if "complaint" in query.lower() or "serious" in query.lower():
            return "Escalate"
        else:
            return "Your query has been resolved by student agent"


class AttendanceAgent:
    def __init__(self):
        self.attendance_record = {}

    def update_attendance(self, student_name, percentage):
        self.attendance_record[student_name] = percentage

    def check_attendance(self, student_name):
        percentage = self.attendance_record.get(student_name, 100)
        if percentage < 60:
            return "Escalate"
        elif percentage < 75:
            return "Warning: attendance below 75%"
        else:
            return "Attendance is satisfactory"


class CoordinatorAgent:
    def handle_issue(self, issue):
        print("\n[Coordinator agent activated]")
        print("Issue received:", issue)

        if issue == "Low attendance critical":
            print("Coordinator escalating to admin...")
            return "Escalate_Admin"
        elif issue == "Student query escalation":
            print("Coordinator reviewing complex query...")
            return "Escalate_Admin"
        else:
            print("Coordinator resolved the issue.")
            return "Resolved"


class AdminAgent:
    def intervene(self, issue):
        print("\n[Human admin intervention required]")
        print("Admin resolving issue:", issue)
        print("Admin has taken necessary action\n")


def main():
    print("================================")
    print("SMART CAMPUS MULTI-AGENT SYSTEM")
    print("================================")

    # create agents
    student_agent = StudentAgent()
    attendance_agent = AttendanceAgent()
    coordinator = CoordinatorAgent()
    admin = AdminAgent()

    # student query handling
    print("\n--- Student Query Handling ---")
    query = input("Enter student query: ")
    response = student_agent.handle_query(query)

    if response == "Escalate":
        coord_response = coordinator.handle_issue("Student query escalation")
        if coord_response == "Escalate_Admin":
            admin.intervene("Complex student query")
    else:
        print("Student Agent Response:", response)

    # attendance monitoring
    print("\n--- Attendance Monitoring ---")
    name = input("Enter student name: ")
    percentage = float(input("Enter attendance percentage: "))

    attendance_agent.update_attendance(name, percentage)
    attendance_status = attendance_agent.check_attendance(name)

    if attendance_status == "Escalate":
        coord_response = coordinator.handle_issue("Low attendance critical")
        if coord_response == "Escalate_Admin":
            admin.intervene("Critical low attendance case")
    else:
        print("Attendance Agent:", attendance_status)


if __name__ == "__main__":
    main()