"""
Medical Records management
"""

from database import get_connection
from patients import view_all_patients
from doctors import view_all_doctors


def add_record():
    print("\n--- Add Medical Record ---")
    view_all_patients()
    pid = input("Patient ID  : ").strip()
    view_all_doctors()
    did       = input("Doctor ID   : ").strip()
    diagnosis = input("Diagnosis   : ").strip()
    prescription = input("Prescription: ").strip()
    notes     = input("Notes       : ").strip()

    if not all([pid, did, diagnosis]):
        print("[!] Patient ID, Doctor ID and Diagnosis are required.")
        return

    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO medical_records (patient_id, doctor_id, diagnosis, prescription, notes) "
            "VALUES (?, ?, ?, ?, ?)",
            (pid, did, diagnosis, prescription, notes)
        )
        conn.commit()
        print("[✓] Medical record added.")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()


def view_records_by_patient():
    pid = input("Enter Patient ID: ").strip()
    conn = get_connection()
    rows = conn.execute("""
        SELECT mr.record_id, p.name AS patient, d.name AS doctor,
               mr.diagnosis, mr.prescription, mr.notes, mr.record_date
        FROM medical_records mr
        JOIN patients p ON p.patient_id = mr.patient_id
        JOIN doctors  d ON d.doctor_id  = mr.doctor_id
        WHERE mr.patient_id = ?
        ORDER BY mr.record_date DESC
    """, (pid,)).fetchall()
    conn.close()

    if not rows:
        print("[i] No records found for this patient.")
        return

    for r in rows:
        print("\n" + "=" * 50)
        print(f"  Record ID    : {r['record_id']}")
        print(f"  Patient      : {r['patient']}")
        print(f"  Doctor       : {r['doctor']}")
        print(f"  Diagnosis    : {r['diagnosis']}")
        print(f"  Prescription : {r['prescription'] or '-'}")
        print(f"  Notes        : {r['notes'] or '-'}")
        print(f"  Date         : {r['record_date']}")
        print("=" * 50)


def view_all_records():
    conn = get_connection()
    rows = conn.execute("""
        SELECT mr.record_id, p.name AS patient, d.name AS doctor,
               mr.diagnosis, mr.record_date
        FROM medical_records mr
        JOIN patients p ON p.patient_id = mr.patient_id
        JOIN doctors  d ON d.doctor_id  = mr.doctor_id
        ORDER BY mr.record_date DESC
    """).fetchall()
    conn.close()

    if not rows:
        print("[i] No medical records found.")
        return

    print("\n" + "-" * 80)
    print(f"{'ID':<5} {'Patient':<20} {'Doctor':<20} {'Diagnosis':<25} Date")
    print("-" * 80)
    for r in rows:
        print(f"{r['record_id']:<5} {r['patient']:<20} {r['doctor']:<20} {r['diagnosis']:<25} {r['record_date'][:10]}")
    print("-" * 80)
