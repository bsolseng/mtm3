import streamlit as st
import json
from fpdf import FPDF

# Load patients
with open("patients.json") as f:
    patients = json.load(f)

# Get pharmacists list
pharmacists = sorted(set(p["pharmacist"] for p in patients))

st.title("MTM Claims Demo App")

# Select pharmacist
pharm_choice = st.selectbox("Select Pharmacist", pharmacists)

# Filter patients for this pharmacist
filtered_patients = [p for p in patients if p["pharmacist"] == pharm_choice]

if filtered_patients:
    # Safely pull patient names
    patient_names = [p.get("name", f"Patient {p['id']}") for p in filtered_patients]
    patient_choice = st.selectbox("Select Patient", patient_names)

    # Match patient safely
    patient = next((p for p in filtered_patients if p.get("name") == patient_choice), None)

    if patient:
        st.subheader("Patient Info")
        st.json(patient)

        # Generate AVS PDF
        if st.button("Generate AVS PDF"):
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, f"After Visit Summary for {patient.get('name', 'Unknown')}", ln=True, align="C")
            pdf.ln(10)
            pdf.cell(200, 10, f"DOB: {patient.get('dob', 'N/A')}   Gender: {patient.get('gender', 'N/A')}", ln=True)
            pdf.cell(200, 10, f"Pharmacist: {patient.get('pharmacist', 'N/A')}", ln=True)
            pdf.ln(10)
            pdf.cell(200, 10, "Medications:", ln=True)
            for med in patient.get("medications", []):
                pdf.cell(200, 10, f"- {med.get('name')} {med.get('dose')} ({med.get('freq')})", ln=True)
            pdf.output("avs.pdf")
            with open("avs.pdf", "rb") as f:
                st.download_button("Download AVS PDF", f, file_name="avs.pdf")
else:
    st.warning("⚠️ No patients found for this pharmacist.")
