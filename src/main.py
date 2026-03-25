from file_simulator import simulate_file_modification
from input_monitor_demo import run_input_capture_demo
from ransom_note_demo import create_demo_note


def menu():
    print("\n=== Threat Behavior Safe Lab ===")
    print("1 - File Simulation")
    print("2 - Input Capture")
    print("3 - Generate Incident Note")
    print("4 - Run All")
    print("0 - Exit")


def main():
    while True:
        menu()
        choice = input("Option: ")

        if choice == "1":
            simulate_file_modification()
        elif choice == "2":
            run_input_capture_demo()
        elif choice == "3":
            create_demo_note()
        elif choice == "4":
            simulate_file_modification()
            run_input_capture_demo()
            create_demo_note()
        elif choice == "0":
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()