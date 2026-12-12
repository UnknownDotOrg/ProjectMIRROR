# Imports
import time

# Define shit
def bootos():
    print("[ OK ] Starting mirrord - MIRROR-OS Daemon.")
    time.sleep(1)
    print("[ OK ] Starting mirrorcli - MIRROR-OS Shell.")
    time.sleep(1)
    print("[ OK ] Starting MIRROR-OS - MIRROR Operating System.")
    time.sleep(1)
    print("LOADING....")
    time.sleep(3)
    print("")
    print("Welcome to MIRROR-OS!")
    print("Type 'help' for available commands.")

def shutdownos():
    print("Goodbye! See you next time!")
    print("======= OS MESSEGES FOR DEBUGGING =======")
    print("Message from mirrordev@mirrorcomputr at 12:12")    
    print("The system will shutdown now!")
    print(" ")
    print("[ OK ] Shutting down mirrord - MIRROR-OS Daemon.")
    time.sleep(1)
    print("[ OK ] Shutting down mirrorcli - MIRROR-OS Shell.")
    time.sleep(1)
    print("[ OK ] Shutting down MIRROR-OS - MIRROR Operating System.")
    time.sleep(3)

# Boot the fake OS
bootos()
while True:
    command = input("mirrordev@mirrorcomputr> ")

    if command == "help":
        print("COMMAND     ACTION")
        print("help        Displays this help")
        print("browser     Starts MIRRORBrowser")
        print("poweroff    Shuts down MIRROR-OS")
        print("reboot      Restarts MIRROR-OS")

    elif command == "poweroff":
        print("Goodbye! See you next time!")
        print("======= OS MESSEGES FOR DEBUGGING =======")
        print("Message from mirrordev@mirrorcomputr at 12:12")
        print("The system will shutdown now!")
        print(" ")
        print("[ OK ] Shutting down mirrord - MIRROR-OS Daemon.")
        time.sleep(1)
        print("[ OK ] Shutting down mirrorcli - MIRROR-OS Shell.")
        time.sleep(1)
        print("[ OK ] Shutting down MIRROR-OS - MIRROR Operating System.")
        time.sleep(3)
        break

    elif command == "reboot":
        shutdownos()
        bootos()

    else:
        print("Command not found: " + command)
        print("Type 'help' for available commands.")
