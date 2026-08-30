import time

start_time = None

choice = input("Enter START: ").upper().strip()

if choice == "START":
    start_time = time.time()
    print("Study session started. The timer is running.")

    while True:
        choice = input().upper().strip()

        if choice == "STOP":
            end_time = time.time()
            study_time = int(end_time - start_time)

            minutes = study_time // 60
            seconds = study_time % 60

            print("Your session has ended.")
            print(f"Study time: {minutes} minutes and {seconds} seconds")
            print("Goodbye!")
            break

        elif choice == "START":
            print("Session already started.")

        else:
            print("Invalid command.")

else:
    print("Invalid command.")
