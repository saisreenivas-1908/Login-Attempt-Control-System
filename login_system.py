import time
import hashlib
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

USERNAME = "admin"

PASSWORD_HASH = hashlib.sha256("Secure@123".encode()).hexdigest()

MAX_ATTEMPTS = 3
LOCKOUT_TIME = 20

failed_attempts = 0

# Create log file
def write_log(message):
    with open("security_log.txt", "a") as log:
        log.write(message + "\n")

print(Fore.CYAN + "=" * 60)
print(Fore.CYAN + "   SMART LOGIN ATTEMPT CONTROL SYSTEM")
print(Fore.CYAN + "=" * 60)

while True:

    username = input("\nEnter Username: ")
    password = input("Enter Password: ")

    entered_password_hash = hashlib.sha256(password.encode()).hexdigest()

    if username == USERNAME and entered_password_hash == PASSWORD_HASH:

        print(Fore.GREEN + "\nAccess Granted Successfully!")

        write_log("SUCCESSFUL LOGIN")

        break

    else:

        failed_attempts += 1

        remaining = MAX_ATTEMPTS - failed_attempts

        print(Fore.RED + "\nInvalid Username or Password!")

        write_log("FAILED LOGIN ATTEMPT")

        if remaining > 0:
            print(Fore.YELLOW + f"Remaining Attempts: {remaining}")

        if failed_attempts >= MAX_ATTEMPTS:

            print(Fore.RED + "\nToo many failed attempts!")
            print(Fore.RED + f"System Locked for {LOCKOUT_TIME} seconds...")

            write_log("ACCOUNT TEMPORARILY LOCKED")

            time.sleep(LOCKOUT_TIME)

            print(Fore.GREEN + "\nSystem Unlocked. Try Again.")

            failed_attempts = 0