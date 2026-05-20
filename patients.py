"""
Patient management operations
"""

from database import get_connection


# ─── CREATE ───────────────────────────────────────────────
def add_patient():
    print("\n--- Add New Patient ---")
    name        = input("Name          : ").strip()
    age         = input("Age           : ").strip()
    gender      = input("Gender (Male/Female/Other): ").strip().capitalize()
    phone       = input("Phone         : ").strip()
    address     = input("Address       : ").strip()
    blood_group = input("Blood Group   : ").strip().upper()

    if not all([name, age, gender, phone]):
        print("[!] Name, Age, Gender and Phone are required.")
        return

    if gender not in ("Male", "Female", "Other"):
        print("[!] Gender must be Male, Female, or Other.")
        return

    try:
        age = int(age)
    except ValueError:
        print("[!] Age must be a number.")
        return

    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO patients (name, age, gender, phone, address, blood_group) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (name, age, gender, phone, address, blood_group)
        )
        conn.commit()
        print("[✓] Patient added successfully.")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()


# ─── READ ────────────────────────────────────────────────
def view_all_patients():
    conn = get_connection()
    rows = conn.execute(
        "SELECT patient_id, name, age, gender, phone, blood_group FROM patients ORDER BY name"
    ).fetchall()
    conn.close()

    if not rows:
        print("\n[i] No patients found.")
        return

    print("\n" + "-" * 70)
    print(f"{'ID':<5} {'Name':<20} {'Age':<5} {'Gender':<8} {'Phone':<14} {'Blood'}")
    print("-" * 70)
    for r in rows:
        print(f"{r['patient_id']:<5} {r['name']:<20} {r['age']:<5} {r['gender']:<8} {r['phone']:<14} {r['blood_group'] or '-'}")
    print("-" * 70)


def search_patient():
    keyword = input("Search by name or phone: ").strip()
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM patients WHERE name LIKE ? OR phone LIKE ?",
        (f"%{keyword}%", f"%{keyword}%")
    ).fetchall()
    conn.close()

    if not rows:
        print("[i] No matching patients.")
        return

    for r in rows:
        _print_patient(r)


def _print_patient(r):
    print("\n" + "=" * 40)
    print(f"  Patient ID  : {r['patient_id']}")
    print(f"  Name        : {r['name']}")
    print(f"  Age/Gender  : {r['age']} / {r['gender']}")
    print(f"  Phone       : {r['phone']}")
    print(f"  Address     : {r['address'] or '-'}")
    print(f"  Blood Group : {r['blood_group'] or '-'}")
    print(f"  Registered  : {r['created_at']}")
    print("=" * 40)


# ─── UPDATE ──────────────────────────────────────────────
def update_patient():
    view_all_patients()
    pid = input("\nEnter Patient ID to update: ").strip()
    conn = get_connection()
    row = conn.execute("SELECT * FROM patients WHERE patient_id=?", (pid,)).fetchone()
    if not row:
        print("[!] Patient not found.")
        conn.close()
        return

    print("(Press Enter to keep existing value)")
    name        = input(f"Name [{row['name']}]          : ").strip() or row['name']
    age_str     = input(f"Age  [{row['age']}]           : ").strip()
    age         = int(age_str) if age_str else row['age']
    phone       = input(f"Phone [{row['phone']}]         : ").strip() or row['phone']
    address     = input(f"Address [{row['address']}]    : ").strip() or row['address']
    blood_group = input(f"Blood [{row['blood_group']}]  : ").strip().upper() or row['blood_group']

    try:
        conn.execute(
            "UPDATE patients SET name=?, age=?, phone=?, address=?, blood_group=? WHERE patient_id=?",
            (name, age, phone, address, blood_group, pid)
        )
        conn.commit()
        print("[✓] Patient updated.")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()


# ─── DELETE ──────────────────────────────────────────────
def delete_patient():
    view_all_patients()
    pid = input("\nEnter Patient ID to delete: ").strip()
    confirm = input(f"Are you sure you want to delete patient {pid}? (yes/no): ")
    if confirm.lower() != "yes":
        print("[i] Cancelled.")
        return

    conn = get_connection()
    conn.execute("DELETE FROM patients WHERE patient_id=?", (pid,))
    conn.commit()
    conn.close()
    print("[✓] Patient deleted (and all related records).")
