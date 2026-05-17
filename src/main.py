import os, sys

# so imports find patient.py, queue_manager.py, file_handler.py inside src/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# so data/queue.json saves at the project root, not inside src/
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from queue_manager import QueueManager


def display_menu():
    print("===== MediQueue Care =====")
    print("1. Check In Patient")
    print("2. Call Next Patient")
    print("3. Record Consultation")
    print("4. View Queue")
    print("5. Search Patient")
    print("6. Daily Summary")
    print("7. Remove Patient")
    print("8. Exit")


def main():
    manager = QueueManager()

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if   choice == "1": manager.checkin()
        elif choice == "2": manager.call_next()
        elif choice == "3": manager.record_consultation()
        elif choice == "4": manager.view_queue()
        elif choice == "5": manager.search()
        elif choice == "6": manager.summary()
        elif choice == "7": manager.remove_patient()
        elif choice == "8":
            print("\nGoodbye!\n")
            break
        else:
            print("\n  Invalid choice.\n")


if __name__ == "__main__":
    main()