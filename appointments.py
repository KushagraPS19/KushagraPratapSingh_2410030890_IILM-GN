"""
Appointment management operations
"""

from database import get_connection
from patients import view_all_patients
from doctors import view_all_doctors


def book_appointment():
    print("\n--- Book Appointment ---")
    view_all_patients()
    pid = input("Enter Patient ID: ").strip()
    view_all_doctors()
    did = input("Enter Doctor ID : ").strip()
    date   = input("Date (YYYY-MM-DD): ").strip()
    time   = input("Time (HH:MM)    : ").strip()
    reason = input("Reason          : ").strip()

    if not all([pid, did, date, time]):
        print("[!] Patient ID, Doctor ID, Date and Time are required.")
        return

    conn = get_connection()

    # Validate patient & doctor exist
    patient = conn.execute("SELECT name FROM patients WHERE patient_id=?", (pid,)).fetchone()
    doctor  = conn.execute("SELECT name FROM doctors  WHERE doctor_id=? AND available=1", (did,)).fetchone()

    if not patient:
        print("[!] Patient not found.")
        conn.close()
        return
    if not doctor:
        print("[!] Doctor not found or not available.")
        conn.close()
        return

    # Check for double-booking
    clash = conn.execute(
        "SELECT 1 FROM appointments WHERE doctor_id=? AND appointment_date=? AND appointment_time=? AND status='Scheduled'",
        (did, date, time)
    ).fetchone()
    if clash:
        print("[!] That doctor already has an appointment at that date/time.")
        conn.close()
        return

    try:
        conn.execute(
            "INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time, reason) "
            "VALUES (?, ?, ?, ?, ?)",
            (pid, did, date, time, reason)
        )
        conn.commit()
        print(f"[✓] Appointment booked for {patient['name']} with Dr. {doctor['name']}.")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()


def view_appointments():
    conn = get_connection()
    rows = conn.execute("""
        SELECT a.appointment_id, p.name AS patient, d.name AS doctor,
               a.appointment_date, a.appointment_time, a.status, a.reason
        FROM appointments a
        JOIN patients p ON p.patient_id = a.patient_id
        JOIN doctors  d ON d.doctor_id  = a.doctor_id
        ORDER BY a.appointment_date, a.appointment_time
    """).fetchall()
    conn.close()

    if not rows:
        print("\n[i] No appointments found.")
        return

    print("\n" + "-" * 90)
    print(f"{'ID':<5} {'Patient':<18} {'Doctor':<18} {'Date':<12} {'Time':<8} {'Status':<12} Reason")
    print("-" * 90)
    for r in rows:
        print(f"{r['appointment_id']:<5} {r['patient']:<18} {r['doctor']:<18} "
              f"{r['appointment_date']:<12} {r['appointment_time']:<8} {r['status']:<12} {r['reason'] or '-'}")
    print("-" * 90)


def update_appointment_status():
    view_appointments()
    aid    = input("\nEnter Appointment ID: ").strip()
    status = input("New Status (Scheduled/Completed/Cancelled): ").strip().capitalize()

    if status not in ("Scheduled", "Completed", "Cancelled"):
        print("[!] Invalid status.")
        return

    conn = get_connection()
    conn.execute("UPDATE appointments SET status=? WHERE appointment_id=?", (status, aid))
    conn.commit()
    conn.close()
    print("[✓] Appointment status updated.")


def cancel_appointment():
    view_appointments()
    aid = input("\nEnter Appointment ID to cancel: ").strip()
    conn = get_connection()
    conn.execute("UPDATE appointments SET status='Cancelled' WHERE appointment_id=?", (aid,))
    conn.commit()
    conn.close()
    print("[✓] Appointment cancelled.")
