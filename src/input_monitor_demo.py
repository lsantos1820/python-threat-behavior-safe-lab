from logger import write_log


def run_input_capture_demo():
    print("\n=== Input Monitor Demo ===")
    user_input = input("Type something: ")

    write_log(f"User input captured: {user_input}")
    print("Input logged safely.")