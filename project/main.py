# main.py
from machine_info import get_machine_info
from echo_server import echo_server
from echo_client import echo_client
from sntp_time import get_sntp_time
from chat_server import chat_server
from chat_client import chat_client
from settings import interactive, demo_errors

def main():
    while True:
        print("\nNetwork Programming Project-1")
        print("1) Machine Information")
        print("2) Echo (Client / Server)")
        print("3) SNTP Time Synchronization")
        print("4) Chat Module (Client / Server)")
        print("5) Settings")
        print("0) Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            get_machine_info()

        elif choice == "2":
            mode = input("Run Echo as (s)erver or (c)lient? ").strip().lower()
            if mode == "s":
                echo_server()
            elif mode == "c":
                echo_client()
            else:
                print("Invalid choice.")

        elif choice == "3":
            get_sntp_time()

        elif choice == "4":
            mode = input("Run Chat as (s)erver or (c)lient? ").strip().lower()
            if mode == "s":
                chat_server()
            elif mode == "c":
                chat_client()
            else:
                print("Invalid choice.")

        elif choice == "5":
            interactive()

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()