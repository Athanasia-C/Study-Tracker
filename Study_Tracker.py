print("===== STUDY TRACKER =====")

import time

start_time = None

lesson = input("What are you studying? ")

choice = input("What do you want to do? ").upper()

while True:

    if choice == "START":
        print(f"Starting {lesson}")
        start_time = time.time()

    elif choice == "STOP":
        if start_time is None:
            print("You need to start a study session first.")
        else:
            print("Stopping study session")
            end_time = time.time()
            study_time = end_time - start_time
            print(f"You studied for {study_time:.2f} seconds.")
            start_time = None

    elif choice == "EXIT":
        print("Goodbye!")
        break

    choice = input().upper()