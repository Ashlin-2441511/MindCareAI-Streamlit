import os
import shutil


# Always use the files inside MindCareAI_Streamlit
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "patients.txt")
BACKUP_FILE = os.path.join(BASE_DIR, "patients_backup.txt")


# ==========================================================
# CREATE FILE
# ==========================================================

def create_file():
    """Create the patient data file using w mode."""

    try:
        with open(DATA_FILE, "w") as file:
            file.write(
                "P001|Ashlin Jose|20|Female|ashlin@gmail.com|9876543210|Anxiety|10-08-2026\n"
            )
            file.write(
                "P002|John Mathew|25|Male|john@gmail.com|9876543211|Depression|10-08-2026\n"
            )
            file.write(
                "P003|Anna Thomas|22|Female|anna@gmail.com|9876543212|Stress|09-08-2026\n"
            )

        return True, "Patient file created successfully."

    except Exception as error:
        return False, f"Unable to create file: {error}"


# ==========================================================
# READ ALL RECORDS
# ==========================================================

def read_records():
    """Read all patient records."""

    try:
        if not os.path.exists(DATA_FILE):
            return []

        with open(DATA_FILE, "r") as file:

            # Demonstrating tell()
            position_before = file.tell()

            # Demonstrating read()
            content = file.read()

            # Demonstrating seek()
            file.seek(0)

            # Demonstrating readlines()
            lines = file.readlines()

            position_after = file.tell()

            print("Position before read:", position_before)
            print("Position after readlines:", position_after)

        records = []

        for line in lines:

            line = line.strip()

            if line:
                records.append(line.split("|"))

        return records

    except FileNotFoundError:
        return []

    except Exception as error:
        print("Error reading file:", error)
        return []


# ==========================================================
# READ USING READLINE()
# ==========================================================

def read_first_record():
    """Demonstrate readline()."""

    try:

        with open(DATA_FILE, "r") as file:

            first_line = file.readline()

        if first_line:
            return first_line.strip().split("|")

        return None

    except FileNotFoundError:
        return None

    except Exception as error:
        print("Error:", error)
        return None


# ==========================================================
# APPEND NEW RECORD
# ==========================================================

def append_record(patient):

    try:

        with open(DATA_FILE, "a") as file:

            record = "|".join(map(str, patient))

            file.write(record + "\n")

        return True, "Patient added successfully."

    except Exception as error:

        return False, f"Unable to add patient: {error}"


# ==========================================================
# SEARCH RECORD
# ==========================================================

def search_record(patient_id):

    try:

        records = read_records()

        for record in records:

            if record[0] == patient_id:
                return record

        return None

    except Exception as error:

        print("Search error:", error)

        return None


# ==========================================================
# UPDATE RECORD
# ==========================================================

def update_record(patient_id, updated_patient):

    try:

        records = read_records()

        found = False

        updated_lines = []

        for record in records:

            if record[0] == patient_id:

                updated_lines.append(
                    "|".join(map(str, updated_patient))
                )

                found = True

            else:

                updated_lines.append(
                    "|".join(record)
                )

        if not found:
            return False, "Patient ID not found."

        # Demonstrating r+ mode
        with open(DATA_FILE, "r+") as file:

            file.seek(0)

            file.writelines(
                line + "\n"
                for line in updated_lines
            )

            # Remove leftover old content
            file.truncate()

        return True, "Patient updated successfully."

    except Exception as error:

        return False, f"Unable to update patient: {error}"


# ==========================================================
# DELETE RECORD
# ==========================================================

def delete_record(patient_id):

    try:

        records = read_records()

        new_records = []

        found = False

        for record in records:

            if record[0] == patient_id:

                found = True

            else:

                new_records.append(record)

        if not found:

            return False, "Patient ID not found."

        # Rewrite remaining records
        with open(DATA_FILE, "w") as file:

            lines = [
                "|".join(record) + "\n"
                for record in new_records
            ]

            file.writelines(lines)

        return True, "Patient deleted successfully."

    except Exception as error:

        return False, f"Unable to delete patient: {error}"


# ==========================================================
# BACKUP FILE
# ==========================================================

def backup_file():

    try:

        if not os.path.exists(DATA_FILE):

            return False, "Patient data file does not exist."

        shutil.copy(DATA_FILE, BACKUP_FILE)

        return True, "Backup created successfully."

    except Exception as error:

        return False, f"Backup failed: {error}"


# ==========================================================
# DEMONSTRATE w+ MODE
# ==========================================================

def demonstrate_w_plus():

    demo_file = "file_demo.txt"

    try:

        with open(demo_file, "w+") as file:

            file.write("MindCare AI File Handling Demo")

            # Move pointer to beginning
            file.seek(0)

            content = file.read()

        # Remove demonstration file
        if os.path.exists(demo_file):
            os.remove(demo_file)

        return content

    except Exception as error:

        return f"w+ demonstration failed: {error}"