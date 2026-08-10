import streamlit as st

from file_manager import (
    create_file,
    read_records,
    read_first_record,
    append_record,
    search_record,
    update_record,
    delete_record,
    backup_file,
    demonstrate_w_plus
)

from validators import (
    validate_patient_id,
    validate_name,
    validate_email,
    validate_phone,
    validate_date
)


st.set_page_config(
    page_title="MindCare AI",
    page_icon="🧠",
    layout="wide"
)


st.title("🧠 MindCare AI")

st.subheader("Mental Wellness Patient Record Management")

st.write("""
Welcome to **MindCare AI**, a Streamlit application developed
for managing mental wellness patient records using Python
text-file handling.
""")



st.sidebar.title("🧠 MindCare AI")

option = st.sidebar.radio(
    "Select an Operation",
    [
        "Home",
        "Add Patient",
        "View Patients",
        "Search Patient",
        "Update Patient",
        "Delete Patient",
        "Backup Data",
        "File Operations",
        "Wellness Insights",
        "Daily Wellness Tip"
    ]
)


if option == "Home":

    st.header("🏠 Welcome to MindCare AI")

    st.write("""
    MindCare AI is a healthcare and mental wellness
    patient record management system.

    This application demonstrates:

    - Text file handling
    - Regular Expression validation
    - CRUD operations
    - Exception handling
    - Streamlit GUI
    - Backup management
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Domain",
            "Mental Wellness"
        )

    with col2:
        st.metric(
            "Storage",
            "patients.txt"
        )

    with col3:
        st.metric(
            "Operations",
            "CRUD"
        )

    st.success(
        "Application is ready to manage patient records! ✅"
    )



elif option == "Add Patient":

    st.header("➕ Add New Patient")

    st.write(
        "Enter the patient information below."
    )

    patient_id = st.text_input(
        "Patient ID",
        placeholder="Example: P011"
    )

    name = st.text_input(
        "Patient Name",
        placeholder="Example: Ashlin Jose"
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=20
    )

    gender = st.selectbox(
        "Gender",
        [
            "Select Gender",
            "Female",
            "Male",
            "Other"
        ]
    )

    email = st.text_input(
        "Email",
        placeholder="Example: ashlin@gmail.com"
    )

    phone = st.text_input(
        "Phone Number",
        placeholder="10 digit phone number"
    )

    condition = st.selectbox(
        "Mental Health Condition",
        [
            "Anxiety",
            "Depression",
            "Stress",
            "Insomnia",
            "PTSD",
            "Burnout",
            "Other"
        ]
    )

    visit_date = st.text_input(
        "Visit Date",
        placeholder="DD-MM-YYYY"
    )

    st.divider()

    if st.button(
        "➕ Add Patient",
        type="primary"
    ):

        try:

            

            validate_patient_id(
                patient_id.strip()
            )

            validate_name(
                name.strip()
            )

            if gender == "Select Gender":
                raise ValueError(
                    "Please select a gender."
                )

            validate_email(
                email.strip()
            )

            validate_phone(
                phone.strip()
            )

            validate_date(
                visit_date.strip()
            )

          

            existing_patient = search_record(
                patient_id.strip()
            )

            if existing_patient:

                st.warning(
                    "Patient ID already exists. "
                    "Please use a different ID."
                )

            else:

                patient = [
                    patient_id.strip(),
                    name.strip(),
                    age,
                    gender,
                    email.strip(),
                    phone.strip(),
                    condition,
                    visit_date.strip()
                ]

                success, message = append_record(
                    patient
                )

                if success:

                    st.success(
                        message
                    )

                    st.info(
                        f"Patient {patient_id.upper()} "
                        "has been added to patients.txt."
                    )

                else:

                    st.error(
                        message
                    )

        except ValueError as error:

            st.error(
                f"❌ Validation Error: {error}"
            )

        except Exception as error:

            st.error(
                f"❌ Unexpected Error: {error}"
            )

elif option == "View Patients":

    st.header("📋 Patient Records")

    try:

        records = read_records()

        if records:

            columns = [
                "Patient ID",
                "Name",
                "Age",
                "Gender",
                "Email",
                "Phone",
                "Condition",
                "Visit Date"
            ]

            data = []

            for record in records:

                if len(record) == 8:

                    data.append(
                        dict(
                            zip(columns, record)
                        )
                    )

            st.dataframe(
                data,
                use_container_width=True,
                hide_index=True
            )

            st.success(
                f"Total patient records: {len(data)}"
            )

        else:

            st.warning(
                "No patient records found."
            )

    except Exception as error:

        st.error(
            f"❌ Unable to read records: {error}"
        )


elif option == "Search Patient":

    st.header("🔍 Search Patient")

    patient_id = st.text_input(
        "Enter Patient ID",
        placeholder="Example: P001"
    )

    if st.button(
        "🔍 Search Patient",
        type="primary"
    ):

        try:

            validate_patient_id(
                patient_id.strip()
            )

            patient = search_record(
                patient_id.strip()
            )

            if patient:

                st.success(
                    "✅ Patient found!"
                )

                columns = [
                    "Patient ID",
                    "Name",
                    "Age",
                    "Gender",
                    "Email",
                    "Phone",
                    "Condition",
                    "Visit Date"
                ]

                patient_data = dict(
                    zip(columns, patient)
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        f"**Patient ID:** "
                        f"{patient_data['Patient ID']}"
                    )

                    st.write(
                        f"**Name:** "
                        f"{patient_data['Name']}"
                    )

                    st.write(
                        f"**Age:** "
                        f"{patient_data['Age']}"
                    )

                    st.write(
                        f"**Gender:** "
                        f"{patient_data['Gender']}"
                    )

                with col2:

                    st.write(
                        f"**Email:** "
                        f"{patient_data['Email']}"
                    )

                    st.write(
                        f"**Phone:** "
                        f"{patient_data['Phone']}"
                    )

                    st.write(
                        f"**Condition:** "
                        f"{patient_data['Condition']}"
                    )

                    st.write(
                        f"**Visit Date:** "
                        f"{patient_data['Visit Date']}"
                    )

            else:

                st.warning(
                    "⚠️ Patient not found."
                )

        except ValueError as error:

            st.error(
                f"❌ Validation Error: {error}"
            )

        except Exception as error:

            st.error(
                f"❌ Search Error: {error}"
            )


elif option == "Update Patient":

    st.header("✏️ Update Patient")

    st.write(
        "Enter the Patient ID and the updated information."
    )

    patient_id = st.text_input(
        "Patient ID",
        placeholder="Example: P001"
    )

    name = st.text_input(
        "Updated Name"
    )

    age = st.number_input(
        "Updated Age",
        min_value=1,
        max_value=120,
        value=20
    )

    gender = st.selectbox(
        "Updated Gender",
        [
            "Female",
            "Male",
            "Other"
        ]
    )

    email = st.text_input(
        "Updated Email"
    )

    phone = st.text_input(
        "Updated Phone Number"
    )

    condition = st.selectbox(
        "Updated Condition",
        [
            "Anxiety",
            "Depression",
            "Stress",
            "Insomnia",
            "PTSD",
            "Burnout",
            "Other"
        ]
    )

    visit_date = st.text_input(
        "Updated Visit Date",
        placeholder="DD-MM-YYYY"
    )

    if st.button(
        "✏️ Update Patient",
        type="primary"
    ):

        try:


            validate_patient_id(
                patient_id.strip()
            )

            validate_name(
                name.strip()
            )

            validate_email(
                email.strip()
            )

            validate_phone(
                phone.strip()
            )

            validate_date(
                visit_date.strip()
            )


            existing_patient = search_record(
                patient_id.strip()
            )

            if not existing_patient:

                st.warning(
                    "⚠️ Patient ID not found."
                )

            else:

                updated_patient = [
                    patient_id.strip(),
                    name.strip(),
                    age,
                    gender,
                    email.strip(),
                    phone.strip(),
                    condition,
                    visit_date.strip()
                ]

                success, message = update_record(
                    patient_id.strip(),
                    updated_patient
                )

                if success:

                    st.success(
                        f"✅ {message}"
                    )

                else:

                    st.error(
                        message
                    )

        except ValueError as error:

            st.error(
                f"❌ Validation Error: {error}"
            )

        except Exception as error:

            st.error(
                f"❌ Update Error: {error}"
            )


elif option == "Delete Patient":

    st.header("🗑️ Delete Patient")

    patient_id = st.text_input(
        "Enter Patient ID",
        placeholder="Example: P001"
    )

    confirm = st.checkbox(
        "I confirm that I want to delete this patient."
    )

    if st.button(
        "🗑️ Delete Patient",
        type="primary"
    ):

        if not confirm:

            st.warning(
                "⚠️ Please confirm deletion first."
            )

        else:

            try:

                validate_patient_id(
                    patient_id.strip()
                )

                success, message = delete_record(
                    patient_id.strip()
                )

                if success:

                    st.success(
                        f"✅ {message}"
                    )

                else:

                    st.warning(
                        message
                    )

            except ValueError as error:

                st.error(
                    f"❌ Validation Error: {error}"
                )

            except Exception as error:

                st.error(
                    f"❌ Delete Error: {error}"
                )


elif option == "Backup Data":

    st.header("💾 Backup Patient Data")

    st.write(
        """
        Create a backup copy of the current patient
        text file.
        """
    )

    if st.button(
        "💾 Create Backup",
        type="primary"
    ):

        try:

            success, message = backup_file()

            if success:

                st.success(
                    f"✅ {message}"
                )

                st.info(
                    "Backup file: patients_backup.txt"
                )

            else:

                st.error(
                    message
                )

        except Exception as error:

            st.error(
                f"❌ Backup Error: {error}"
            )



elif option == "File Operations":

    st.header("📁 File Handling Demonstration")

    st.write(
        "This section demonstrates the file opening modes and file handling methods required for the program."
    )

    st.subheader("1️⃣ Create File — `w` Mode")

    st.write(
        "Creates or overwrites the patient data file."
    )

    if st.button("Create / Reset Patient File"):

        try:

            success, message = create_file()

            if success:

                st.success(message)

            else:

                st.error(message)

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("2️⃣ Read File — `r` Mode")

    if st.button("Read All Patient Records"):

        try:

            records = read_records()

            if records:

                st.success(
                    f"Successfully read {len(records)} record(s)."
                )

                columns = [
                    "Patient ID",
                    "Name",
                    "Age",
                    "Gender",
                    "Email",
                    "Phone",
                    "Condition",
                    "Visit Date"
                ]

                data = []

                for record in records:

                    if len(record) == 8:

                        data.append(
                            dict(
                                zip(columns, record)
                            )
                        )

                st.dataframe(
                    data,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.warning("No records available.")

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("3️⃣ `readline()` Demonstration")

    if st.button("Read First Patient"):

        try:

            record = read_first_record()

            if record:

                st.success("First record retrieved:")

                st.write(record)

            else:

                st.warning("No records available.")

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("4️⃣ `a` Mode — Append Record")

    if st.button("Demonstrate Append"):

        try:

            sample_record = [
                "P999",
                "Demo Patient",
                25,
                "Other",
                "demo@gmail.com",
                "9876543210",
                "Stress",
                "10-08-2026"
            ]

            existing = search_record("P999")

            if existing:

                st.info("Demo record P999 already exists.")

            else:

                success, message = append_record(sample_record)

                if success:

                    st.success(message)

                else:

                    st.error(message)

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("5️⃣ `w+` Mode Demonstration")

    if st.button("Run w+ Demonstration"):

        try:

            result = demonstrate_w_plus()

            st.success(f"Result: {result}")

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("6️⃣ File Pointer Demonstration")

    if st.button("Demonstrate seek() and tell()"):

        try:

            with open("patients.txt", "r") as file:

                initial_position = file.tell()

                first_line = file.readline()

                after_read_position = file.tell()

                file.seek(0)

                reset_position = file.tell()

            st.success("seek() and tell() demonstrated successfully.")

            st.write(
                f"Initial position: {initial_position}"
            )

            st.write(
                f"Position after readline(): {after_read_position}"
            )

            st.write(
                f"Position after seek(0): {reset_position}"
            )

            st.write(
                f"First line: {first_line}"
            )

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("7️⃣ `write()` and `writelines()` Demonstration")

    if st.button("Demonstrate write() and writelines()"):

        try:

            demo_file = "file_methods_demo.txt"

            with open(demo_file, "w") as file:

                file.write("MindCare AI File Handling\n")

            with open(demo_file, "a") as file:

                file.writelines(
                    [
                        "Patient record demonstration\n",
                        "File handling methods demonstration\n"
                    ]
                )

            with open(demo_file, "r") as file:

                content = file.read()

            st.success(
                "write() and writelines() demonstrated successfully."
            )

            st.text(content)

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("8️⃣ `r+` Mode Demonstration")

    if st.button("Demonstrate r+ Mode"):

        try:

            demo_file = "rplus_demo.txt"

            with open(demo_file, "w") as file:

                file.write("MindCare AI")

            with open(demo_file, "r+") as file:

                original = file.read()

                file.seek(0)

                file.write("MindCare")

                file.seek(0)

                updated = file.read()

            st.success(
                "r+ mode demonstrated successfully."
            )

            st.write(
                f"Original content: {original}"
            )

            st.write(
                f"Updated content: {updated}"
            )

        except Exception as error:

            st.error(f"❌ Error: {error}")

    st.divider()

    st.subheader("9️⃣ File Handling Methods")

    st.write(
        "read() → Reads complete file content"
    )

    st.write(
        "readline() → Reads one line"
    )

    st.write(
        "readlines() → Reads all lines"
    )

    st.write(
        "write() → Writes a string"
    )

    st.write(
        "writelines() → Writes multiple lines"
    )

    st.write(
        "seek() → Moves the file pointer"
    )

    st.write(
        "tell() → Returns the current file pointer position"
    )

    st.write(
        "close() → Closes the file"
    )

    st.success(
        "All required file opening modes and file handling methods are demonstrated in this section."
    )


elif option == "Wellness Insights":

    st.header("📊 Mental Wellness Insights")

    try:

        records = read_records()

        if not records:

            st.warning(
                "No patient records available."
            )

        else:


            total_patients = len(records)

            condition_counts = {}

            for patient in records:

                condition = patient[6]

                condition_counts[condition] = (
                    condition_counts.get(condition, 0) + 1
                )

            st.subheader("📋 Patient Statistics")

            col1, col2, col3 = st.columns(3)


            with col1:

                st.metric(
                    "👥 Total Patients",
                    total_patients
                )


            with col2:

                st.metric(
                    "🧠 Different Conditions",
                    len(condition_counts)
                )


            with col3:

                most_common = max(
                    condition_counts,
                    key=condition_counts.get
                )

                st.metric(
                    "📋 Most Common Condition",
                    most_common
                )


            st.divider()

            st.subheader(
                "🧠 Mental Wellness Condition Distribution"
            )

            st.bar_chart(
                condition_counts
            )


            st.divider()


            st.subheader(
                "📊 Condition Summary"
            )

            for condition, count in condition_counts.items():

                percentage = (
                    count / total_patients
                ) * 100

                st.write(
                    f"**{condition}** — "
                    f"{count} patient(s) "
                    f"({percentage:.1f}%)"
                )

    except Exception as error:

        st.error(
            f"❌ Unable to generate wellness insights: {error}"
        )
elif option == "Daily Wellness Tip":

    st.header("🌿 Daily Wellness Tip")

    st.write(
        "Take a few moments today to focus on your "
        "mental wellbeing."
    )

    st.divider()

    st.subheader("💚 A Little Reminder")

    st.info(
        "Your mental wellbeing matters. "
        "Take time to rest, breathe, and take care of yourself."
    )

    tips = [
        "🧘 Take a few deep breaths and relax for a moment.",
        "💧 Stay hydrated and take regular breaks during the day.",
        "🌸 Spend some time doing something you enjoy.",
        "🚶 A short walk can help refresh your mind.",
        "😴 Try to maintain a healthy sleep routine.",
        "💙 Talk to someone you trust when you feel overwhelmed.",
        "🌿 Take a few minutes away from screens and relax.",
        "📖 Spend a few quiet minutes reflecting on your day."
    ]

    if st.button("🌿 Get Wellness Tip", type="primary"):

        import random

        tip = random.choice(tips)

        st.success(tip)

        st.toast(
            "A little wellness reminder for you! 🧠✨"
        )

        st.balloons()   
