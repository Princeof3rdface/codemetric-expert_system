def get_binary_choice(question):
    """Ensures input handles unexpected entries gracefully by forcing yes/no."""
    while True:
        choice = input(f"{question} (yes/no): ").strip().lower()
        if choice in ['yes', 'y']:
            return True
        if choice in ['no', 'n']:
            return False
        print("Invalid input. Please type 'yes' or 'no'.")

def diagnose_computer():
    print("=========================================")
    print("   CODMETRIC COMPUTER DIAGNOSIS SYSTEM   ")
    print("=========================================")
    print("Answer the following questions to troubleshoot your PC issue.\n")

    # Question Tree (If-Then Rules)
    power = get_binary_choice("Does the computer turn on at all? (Lights/Fans running)")

    if not power:
        # Rule 1: No Power
        cables = get_binary_choice("Are the power cables and wall switch properly connected?")
        if not cables:
            print("\n[Diagnosis]: Loose or Unplugged Power Cable")
            print("Reasoning: The system has no signs of life, and you indicated that cables aren't fully secure. Check the main power cord and wall socket connections.")
        else:
            print("\n[Diagnosis]: Faulty Power Supply Unit (PSU) or Motherboard Failure")
            print("Reasoning: The machine is plugged into a working outlet but shows zero power activity, suggesting an internal hardware component failure.")
    
    else:
        display = get_binary_choice("Is there anything showing up on the screen/monitor?")
        
        if not display:
            # Rule 2: Powers on but black screen
            ram_beep = get_binary_choice("Do you hear continuous beeping sounds from the CPU tower?")
            if ram_beep:
                print("\n[Diagnosis]: Loose or Faulty RAM Module")
                print("Reasoning: Fans are spinning but the display is blank while motherboard error codes (beeps) are active. This typically indicates a memory seating issue.")
            else:
                print("\n[Diagnosis]: Display Cable or Monitor Failure")
                print("Reasoning: The PC is running and no system error codes are sounding, meaning the issue is likely isolated to the HDMI/DisplayPort cable or the monitor itself.")
        
        else:
            os_boot = get_binary_choice("Does the operating system (Windows/Linux) load up fully?")
            
            if not os_boot:
                # Rule 3: Stuck on boot screen
                print("\n[Diagnosis]: Boot Drive Failure or Corrupted OS")
                print("Reasoning: The screen displays initial startup logos but cannot access the drive sectors required to load the main software layer.")
            
            else:
                # Rule 4: System runs but has performance issues
                overheating = get_binary_choice("Does the computer freeze or suddenly turn off after a few minutes of heavy use?")
                if overheating:
                    print("\n[Diagnosis]: CPU Overheating Issues")
                    print("Reasoning: Thermal security switches automatically cut power or freeze cycles if the processor temperatures exceed safety limits. Check dust accumulation and thermal paste.")
                else:
                    print("\n[Diagnosis]: Software Congestion or Background Malware")
                    print("Reasoning: The hardware is running optimally without thermal shutoffs, suggesting background resource drainage or software bloat is impacting performance.")

    print("\n=========================================")

if __name__ == "__main__":
    diagnose_computer()