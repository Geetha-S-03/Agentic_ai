import streamlit as st
from hospital import *

st.title("🏥 Smart Hospital Multi-Agent System")

patient_agent = PatientAgent()
appointment_agent = AppointmentAgent()
doctor_agent = DoctorAgent()
nurse_agent = NurseAgent()
pharmacy_agent = PharmacyAgent()
admin_agent = AdminAgent()

patient_name = st.text_input("Enter patient name")

if patient_name:

    query = st.text_input("Enter your query")

    if st.button("Submit Query"):

        response = patient_agent.handle_query(query)

        if response == "Escalate":
            doctor_response = doctor_agent.handle_case("Critical emergency")

            if doctor_response == "Escalate_Admin":
                st.write(admin_agent.intervene("Emergency case"))

        elif response == "Medicine_Query":
            medicine = st.text_input("Enter medicine name")

            if medicine:
                st.write(pharmacy_agent.check_medicine(medicine))

        elif response == "Check_Appointment":
            st.write(appointment_agent.check_appointment(patient_name))

        else:
            st.write("Query resolved by Patient Agent")

    condition = st.selectbox("Select condition", ["stable","critical","unstable"])

    if st.button("Check Condition"):

        nurse_status = nurse_agent.monitor_patient(condition)

        st.write("Nurse Status:", nurse_status)

        if nurse_status == "Escalate_Doctor":
            st.write("Doctor:", doctor_agent.handle_case("Critical emergency"))

    doctor = st.text_input("Doctor name for appointment")

    if st.button("Book Appointment"):

        booking = appointment_agent.book_appointment(patient_name, doctor)

        st.write(booking)

    record = st.text_input("Add medical record")

    if st.button("Save Record"):

        patient_agent.add_medical_record(patient_name, record)

        st.write(patient_agent.get_medical_history(patient_name))