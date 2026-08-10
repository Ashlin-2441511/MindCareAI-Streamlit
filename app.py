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


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="MindCare AI",
    page_icon="🧠",
    layout="wide"
)


# ==========================================================
# APPLICATION TITLE
# ==========================================================

st.title("🧠 MindCare AI")

st.subheader("Mental Wellness Patient Record Management")

st.write("""
Welcome to **MindCare AI**, a Streamlit application developed
for managing mental wellness patient records using Python
text-file handling.
""")


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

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


# ==========================================================
# HOME
# ==========================================================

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


# ==========================================================
# ADD PATIENT
# ==========================================================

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

            # -----------------------------------------
            # INPUT VALIDATION
            # -----------------------------------------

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

            # -----------------------------------------
            # DUPLICATE ID CHECK
            # -----------------------------------------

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


# ==========================================================
# VIEW PATIENTS
# ==========================================================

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


# ==========================================================
# SEARCH PATIENT
# ==========================================================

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


# ==========================================================
# UPDATE PATIENT
# ==========================================================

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

            # -----------------------------------------
            # VALIDATION
            # -----------------------------------------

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

            # -----------------------------------------
            # CHECK WHETHER PATIENT EXISTS
            # -----------------------------------------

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


# ==========================================================
# DELETE PATIENT
# ==========================================================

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


# ==========================================================
# BACKUP DATA
# ==========================================================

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


# ==========================================================
# FILE OPERATIONS
# ==========================================================

elif option == "File Operations":

    st.header("📁 File Handling Demonstration")

    st.write(
        """
        This section demonstrates the file opening modes
        and file handling methods required for the program.
        """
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

            # -----------------------------------------
            # TOTAL PATIENTS
            # -----------------------------------------

            total_patients = len(records)


            # -----------------------------------------
            # COUNT CONDITIONS
            # -----------------------------------------

            condition_counts = {}

            for patient in records:

                # Condition is the 7th field
                # Index: 6

                condition = patient[6]

                condition_counts[condition] = (
                    condition_counts.get(condition, 0) + 1
                )


            # -----------------------------------------
            # STATISTICS
            # -----------------------------------------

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


            # -----------------------------------------
            # BAR CHART
            # -----------------------------------------

            st.subheader(
                "🧠 Mental Wellness Condition Distribution"
            )

            st.bar_chart(
                condition_counts
            )


            st.divider()


            # -----------------------------------------
            # CONDITION SUMMARY
            # -----------------------------------------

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
    # ------------------------------------------------------
    # CREATE FILE - w MODE
    # ------------------------------------------------------

    st.subheader("1️⃣ Create File — `w` Mode")

    st.write(
        "Creates or overwrites the patient data file."
    )

    if st.button(
        "Create / Reset Patient File"
    ):

        try:

            success, message = create_file()

            if success:

                st.success(
                    message
                )

            else:

                st.error(
                    message
                )

        except Exception as error:

            st.error(
                f"❌ Error: {error}"
            )


    st.divider()


    # ------------------------------------------------------
    # READLINE
    # ------------------------------------------------------

    st.subheader("2️⃣ `readline()` Demonstration")

    if st.button(
        "Read First Patient"
    ):

        try:

            record = read_first_record()

            if record:

                st.success(
                    "First record retrieved:"
                )

                st.write(record)

            else:

                st.warning(
                    "No records available."
                )

        except Exception as error:

            st.error(
                f"❌ Error: {error}"
            )


    st.divider()


    # ------------------------------------------------------
    # w+ MODE
    # ------------------------------------------------------

    st.subheader("3️⃣ `w+` Mode Demonstration")

    if st.button(
        "Run w+ Demonstration"
    ):

        try:

            result = demonstrate_w_plus()

            st.success(
                f"Result: {result}"
            )

        except Exception as error:

            st.error(
                f"❌ Error: {error}"
            )


    st.divider()


    # ------------------------------------------------------
    # FILE METHODS
    # ------------------------------------------------------

    st.subheader(
        "4️⃣ File Handling Methods Used"
    )

    st.markdown(
        """
        **Opening Modes**

        - `w` → Create/overwrite file
        - `r` → Read file
        - `a` → Append records
        - `r+` → Read and update file
        - `w+` → Write and read file

        **File Methods**

        - `read()` → Reads complete file content
        - `readline()` → Reads one line
        - `readlines()` → Reads all lines
        - `write()` → Writes a string
        - `writelines()` → Writes multiple lines
        - `seek()` → Moves file pointer
        - `tell()` → Returns file pointer position
        - `close()` → Closes the file
        """
    )

    st.info(
        "The application uses `with open(...)`, "
        "so files are automatically closed after operations."
    )