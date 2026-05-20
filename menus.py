"""
Menu system for Hospital Management System
"""

from patients     import add_patient, view_all_patients, search_patient, update_patient, delete_patient
from doctors      import add_doctor, view_all_doctors, search_doctor, update_doctor, delete_doctor
from appointments import book_appointment, view_appointments, update_appointment_status, cancel_appointment
from records      import add_record, view_all_records, view_records_by_patient
from billing      import generate_bill, view_bills, mark_bill_paid, view_patient_bills


# ─── SUB-MENUS ───────────────────────────────────────────

def patient_menu():
    while True:
        print("""
╔══ PATIENT MANAGEMENT ══╗
  1. Add Patient
  2. View All Patients
  3. Search Patient
  4. Update Patient
  5. Delete Patient
  0. Back
╚════════════════════════╝""")
        choice = input("Select: ").strip()
        if   choice == "1": add_patient()
        elif choice == "2": view_all_patients()
        elif choice == "3": search_patient()
        elif choice == "4": update_patient()
        elif choice == "5": delete_patient()
        elif choice == "0": break
        else: print("[!] Invalid option.")


def doctor_menu():
    while True:
        print("""
╔══ DOCTOR MANAGEMENT ══╗
  1. Add Doctor
  2. View All Doctors
  3. Search Doctor
  4. Update Doctor
  5. Delete Doctor
  0. Back
╚═══════════════════════╝""")
        choice = input("Select: ").strip()
        if   choice == "1": add_doctor()
        elif choice == "2": view_all_doctors()
        elif choice == "3": search_doctor()
        elif choice == "4": update_doctor()
        elif choice == "5": delete_doctor()
        elif choice == "0": break
        else: print("[!] Invalid option.")


def appointment_menu():
    while True:
        print("""
╔══ APPOINTMENT MANAGEMENT ══╗
  1. Book Appointment
  2. View All Appointments
  3. Update Appointment Status
  4. Cancel Appointment
  0. Back
╚════════════════════════════╝""")
        choice = input("Select: ").strip()
        if   choice == "1": book_appointment()
        elif choice == "2": view_appointments()
        elif choice == "3": update_appointment_status()
        elif choice == "4": cancel_appointment()
        elif choice == "0": break
        else: print("[!] Invalid option.")


def records_menu():
    while True:
        print("""
╔══ MEDICAL RECORDS ══╗
  1. Add Medical Record
  2. View All Records
  3. View Records by Patient
  0. Back
╚═════════════════════╝""")
        choice = input("Select: ").strip()
        if   choice == "1": add_record()
        elif choice == "2": view_all_records()
        elif choice == "3": view_records_by_patient()
        elif choice == "0": break
        else: print("[!] Invalid option.")


def billing_menu():
    while True:
        print("""
╔══ BILLING ══╗
  1. Generate Bill
  2. View All Bills
  3. View Bills by Patient
  4. Mark Bill as Paid
  0. Back
╚═════════════╝""")
        choice = input("Select: ").strip()
        if   choice == "1": generate_bill()
        elif choice == "2": view_bills()
        elif choice == "3": view_patient_bills()
        elif choice == "4": mark_bill_paid()
        elif choice == "0": break
        else: print("[!] Invalid option.")


# ─── MAIN MENU ───────────────────────────────────────────

def main_menu():
    while True:
        print("""
╔══════════════════════════════╗
║   HOSPITAL MANAGEMENT SYSTEM ║
╠══════════════════════════════╣
║  1. Patient Management       ║
║  2. Doctor Management        ║
║  3. Appointment Management   ║
║  4. Medical Records          ║
║  5. Billing                  ║
║  0. Exit                     ║
╚══════════════════════════════╝""")
        choice = input("Select: ").strip()
        if   choice == "1": patient_menu()
        elif choice == "2": doctor_menu()
        elif choice == "3": appointment_menu()
        elif choice == "4": records_menu()
        elif choice == "5": billing_menu()
        elif choice == "0":
            print("\n[✓] Goodbye!\n")
            break
        else:
            print("[!] Invalid option.")
