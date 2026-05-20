"""
Hospital Management System - Main Entry Point
"""

from database import initialize_db
from menus import main_menu


def main():
    print("\n" + "=" * 50)
    print("   HOSPITAL MANAGEMENT SYSTEM")
    print("=" * 50)
    initialize_db()
    main_menu()


if __name__ == "__main__":
    main()
