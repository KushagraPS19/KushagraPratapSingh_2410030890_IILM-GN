"""
Doctor management operations
"""

from database import get_connection


def add_doctor():
    print("\n--- Add New Doctor ---")
    name           = input("Name           : ").strip()
    specialization = input("Specialization : ").strip()
    phone          = input("Phone          : ").strip()
    email          = input("Email          : ").strip()

    if not all([name, specialization, phone]):
        print("[!] Name, Specialization and Phone are required.")
        return

    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO doctors (name, specialization, phone, email) VALUES (?, ?, ?, ?)",
            (name, specialization, phone, email)
        )
        conn.commit()
        print("[✓] Doctor added successfully.")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()


def view_all_doctors():
    conn = get_connection()
    rows = conn.execute(
        "SELECT doctor_id, name, specialization, phone, available FROM doctors ORDER BY name"
    ).fetchall()
    conn.close()

    if not rows:
        print("\n[i] No doctors found.")
        return

    print("\n" + "-" * 70)
    print(f"{'ID':<5} {'Name':<22} {'Specialization':<22} {'Phone':<15} {'Available'}")
    print("-" * 70)
    for r in rows:
        avail = "Yes" if r['available'] else "No"
        print(f"{r['doctor_id']:<5} {r['name']:<22} {r['specialization']:<22} {r['phone']:<15} {avail}")
    print("-" * 70)


def search_doctor():
    keyword = input("Search by name or specialization: ").strip()
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM doctors WHERE name LIKE ? OR specialization LIKE ?",
        (f"%{keyword}%", f"%{keyword}%")
    ).fetchall()
    conn.close()

    if not rows:
        print("[i] No matching doctors.")
        return

    for r in rows:
        _print_doctor(r)


def _print_doctor(r):
    print("\n" + "=" * 42)
    print(f"  Doctor ID      : {r['doctor_id']}")
    print(f"  Name           : {r['name']}")
    print(f"  Specialization : {r['specialization']}")
    print(f"  Phone          : {r['phone']}")
    print(f"  Email          : {r['email'] or '-'}")
    print(f"  Available      : {'Yes' if r['available'] else 'No'}")
    print("=" * 42)


def update_doctor():
    view_all_doctors()
    did = input("\nEnter Doctor ID to update: ").strip()
    conn = get_connection()
    row = conn.execute("SELECT * FROM doctors WHERE doctor_id=?", (did,)).fetchone()
    if not row:
        print("[!] Doctor not found.")
        conn.close()
        return

    print("(Press Enter to keep existing value)")
    name           = input(f"Name [{row['name']}]                : ").strip() or row['name']
    specialization = input(f"Specialization [{row['specialization']}]: ").strip() or row['specialization']
    phone          = input(f"Phone [{row['phone']}]              : ").strip() or row['phone']
    email          = input(f"Email [{row['email']}]              : ").strip() or row['email']
    avail_str      = input(f"Available (1=Yes,0=No) [{row['available']}] : ").strip()
    available      = int(avail_str) if avail_str in ("0", "1") else row['available']

    try:
        conn.execute(
            "UPDATE doctors SET name=?, specialization=?, phone=?, email=?, available=? WHERE doctor_id=?",
            (name, specialization, phone, email, available, did)
        )
        conn.commit()
        print("[✓] Doctor updated.")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()


def delete_doctor():
    view_all_doctors()
    did = input("\nEnter Doctor ID to delete: ").strip()
    confirm = input(f"Delete doctor {did}? This also removes their appointments. (yes/no): ")
    if confirm.lower() != "yes":
        print("[i] Cancelled.")
        return
    conn = get_connection()
    conn.execute("DELETE FROM doctors WHERE doctor_id=?", (did,))
    conn.commit()
    conn.close()
    print("[✓] Doctor deleted.")
