from patient import Patient
from file_handler import FileHandler


class QueueManager:

    def __init__(self):
        self.patients = self._load()

    # ---------- helpers ----------

    def _load(self):
        patients = []
        for e in FileHandler.load():
            p = Patient(e["queue_number"], e["name"], e["age"], e["concern"])
            p.status       = e["status"]
            p.diagnosis    = e["diagnosis"]
            p.prescription = e["prescription"]
            p.checkin_time = e["checkin_time"]
            p.done_time    = e["done_time"]
            patients.append(p)
        return patients

    def _save(self):
        FileHandler.save([p.to_dict() for p in self.patients])

    def _next_number(self):
        return max((p.queue_number for p in self.patients), default=0) + 1

    def _find(self, number):
        for p in self.patients:
            if p.queue_number == number:
                return p
        return None

    def _ask_int(self, prompt):
        while True:
            try:
                val = int(input(prompt))
                if val > 0:
                    return val
                print("  Please enter a positive number.")
            except ValueError:
                print("  Invalid input. Please enter a number.")

    # ---------- menu actions ----------

    def checkin(self):
        print("\n--- Check In Patient ---")
        name = input("  Full name   : ").strip()
        if not name:
            print("  Name cannot be empty.")
            return

        age = self._ask_int("  Age         : ")

        concern = input("  Concern     : ").strip()
        if not concern:
            print("  Concern cannot be empty.")
            return

        no = self._next_number()
        self.patients.append(Patient(no, name, age, concern))
        self._save()
        print(f"\n  Patient checked in successfully! Queue number: #{no}\n")

    def call_next(self):
        print("\n--- Call Next Patient ---")
        waiting = [p for p in self.patients if p.status == "Waiting"]
        if not waiting:
            print("  No patients are currently waiting.\n")
            return

        next_p = min(waiting, key=lambda p: p.queue_number)
        next_p.status = "In Consultation"
        self._save()
        print(f"  Successfully called: #{next_p.queue_number} - {next_p.name}")
        print(f"  Concern: {next_p.concern}\n")

    def record_consultation(self):
        print("\n--- Record Consultation ---")
        in_consult = [p for p in self.patients if p.status == "In Consultation"]
        if not in_consult:
            print("  No patient is currently in consultation.\n")
            return

        print("  Currently in consultation:")
        for p in in_consult:
            print(f"    #{p.queue_number} - {p.name}")

        no = self._ask_int("\n  Enter queue number: ")
        patient = self._find(no)

        if not patient or patient.status != "In Consultation":
            print("  Patient not found or not in consultation.\n")
            return

        diagnosis    = input("  Diagnosis    : ").strip()
        prescription = input("  Prescription : ").strip()

        if not diagnosis or not prescription:
            print("  Diagnosis and prescription cannot be empty.\n")
            return

        patient.consult(diagnosis, prescription)
        self._save()
        print(f"\n  Consultation recorded successfully for {patient.name}. Status: Done\n")

    def view_queue(self):
        print("\n--- View Queue ---")
        if not self.patients:
            print("  No patients in the system.\n")
            return

        waiting    = [p for p in self.patients if p.status == "Waiting"]
        in_consult = [p for p in self.patients if p.status == "In Consultation"]
        done       = [p for p in self.patients if p.status == "Done"]

        print(f"  Waiting: {len(waiting)}  |  In Consultation: {len(in_consult)}  |  Done: {len(done)}\n")

        for label, group in [("WAITING", waiting), ("IN CONSULTATION", in_consult), ("DONE", done)]:
            if group:
                print(f"  [ {label} ]")
                for p in group:
                    print(f"    #{p.queue_number:<3} {p.name:<20} Age: {p.age}  |  {p.concern}")
                print()

    def search(self):
        print("\n--- Search Patient ---")
        kw = input("  Enter name to search: ").strip().lower()
        found = [p for p in self.patients if kw in p.name.lower()]

        if not found:
            print("  No matching patient found.\n")
            return

        print(f"\n  {len(found)} result(s) found:")
        for p in found:
            print(f"""
    #{p.queue_number} {p.name}  |  Age: {p.age}
    Concern      : {p.concern}
    Status       : {p.status}
    Diagnosis    : {p.diagnosis or 'N/A'}
    Prescription : {p.prescription or 'N/A'}
    Check-in     : {p.checkin_time}""")
        print()

    def summary(self):
        print("\n--- Daily Summary ---")
        if not self.patients:
            print("  No patient data available yet.\n")
            return

        waiting    = [p for p in self.patients if p.status == "Waiting"]
        in_consult = [p for p in self.patients if p.status == "In Consultation"]
        done       = [p for p in self.patients if p.status == "Done"]
        avg_age    = sum(p.age for p in self.patients) / len(self.patients)

        print(f"  Total Patients  : {len(self.patients)}")
        print(f"  Waiting         : {len(waiting)}")
        print(f"  In Consultation : {len(in_consult)}")
        print(f"  Done            : {len(done)}")
        print(f"  Average Age     : {avg_age:.1f} yrs")

        if done:
            print("\n  Completed Consultations:")
            for p in done:
                print(f"    #{p.queue_number} {p.name:<20} | {p.diagnosis}")
        print()

    def remove_patient(self):
        print("\n--- Remove Patient ---")
        self.view_queue()
        if not self.patients:
            return

        no = self._ask_int("  Enter queue number to remove: ")
        patient = self._find(no)

        if not patient:
            print("  Patient not found.\n")
            return

        self.patients.remove(patient)
        self._save()
        print(f"\n  #{no} {patient.name} removed successfully.\n")
