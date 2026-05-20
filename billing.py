"""
Billing management
"""

from database import get_connection
from patients import view_all_patients


def generate_bill():
    print("\n--- Generate Bill ---")
    view_all_patients()
    pid = input("Patient ID    : ").strip()
    aid = input("Appointment ID (or leave blank): ").strip() or None
    amount = input("Amount (INR)  : ").strip()

    if not all([pid, amount]):
        print("[!] Patient ID and Amount are required.")
        return

    try:
        amount = float(amount)
    except ValueError:
        print("[!] Amount must be a number.")
        return

    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO billing (patient_id, appointment_id, amount) VALUES (?, ?, ?)",
            (pid, aid, amount)
        )
        conn.commit()
        print(f"[✓] Bill of ₹{amount:.2f} generated for Patient ID {pid}.")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()


def view_bills():
    conn = get_connection()
    rows = conn.execute("""
        SELECT b.bill_id, p.name AS patient, b.amount, b.paid, b.bill_date, b.appointment_id
        FROM billing b
        JOIN patients p ON p.patient_id = b.patient_id
        ORDER BY b.bill_date DESC
    """).fetchall()
    conn.close()

    if not rows:
        print("[i] No bills found.")
        return

    print("\n" + "-" * 75)
    print(f"{'BillID':<8} {'Patient':<20} {'Amount (₹)':<14} {'Status':<12} {'Appt ID':<10} Date")
    print("-" * 75)
    for r in rows:
        status = "Paid" if r['paid'] else "Pending"
        appt   = str(r['appointment_id']) if r['appointment_id'] else "-"
        print(f"{r['bill_id']:<8} {r['patient']:<20} {r['amount']:<14.2f} {status:<12} {appt:<10} {r['bill_date'][:10]}")
    print("-" * 75)


def mark_bill_paid():
    view_bills()
    bid = input("\nEnter Bill ID to mark as paid: ").strip()
    conn = get_connection()
    row = conn.execute("SELECT * FROM billing WHERE bill_id=?", (bid,)).fetchone()
    if not row:
        print("[!] Bill not found.")
        conn.close()
        return
    if row['paid']:
        print("[i] Bill is already marked as paid.")
        conn.close()
        return
    conn.execute("UPDATE billing SET paid=1 WHERE bill_id=?", (bid,))
    conn.commit()
    conn.close()
    print(f"[✓] Bill {bid} marked as paid.")


def view_patient_bills():
    pid = input("Enter Patient ID: ").strip()
    conn = get_connection()
    rows = conn.execute("""
        SELECT b.bill_id, b.amount, b.paid, b.bill_date
        FROM billing b WHERE b.patient_id=?
        ORDER BY b.bill_date DESC
    """, (pid,)).fetchall()
    conn.close()

    if not rows:
        print("[i] No bills found for this patient.")
        return

    total    = sum(r['amount'] for r in rows)
    pending  = sum(r['amount'] for r in rows if not r['paid'])

    for r in rows:
        status = "Paid" if r['paid'] else "Pending"
        print(f"  Bill {r['bill_id']}: ₹{r['amount']:.2f}  [{status}]  {r['bill_date'][:10]}")

    print(f"\n  Total: ₹{total:.2f}  |  Pending: ₹{pending:.2f}")
