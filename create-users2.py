#!/usr/bin/python3

import os
import re
import sys

def main():
    # wWe open the terminal device directly to ask the question
    # This prevents the script from reading the answer from your input file
    try:
        with open('/dev/tty', 'r') as tty:
            print("Run in dry-run mode? (Y/N): ", end="", flush=True)
            choice = tty.readline().strip().lower()
    except:
        # If /dev/tty fails (like in some automated environments), default to dry-run
        choice = 'y'
    
    dry_run = (choice == 'y')

    for line in sys.stdin:
        # Check for comment lines
        match = re.match("^#", line)
        fields = line.strip().split(':')

        # Handle invalid or skipped lines
        if match or len(fields) != 5:
            if dry_run:
                if match:
                    print("Skipping comment line...")
                else:
                    print("ERROR: Invalid line (does not have 5 fields):", line.strip())
            continue

        # Extract user data
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3], fields[2])
        groups = fields[4].split(',')

        print(f"==> Creating account for {username}...")
        cmd = f"/usr/sbin/adduser --disabled-password --gecos '{gecos}' {username}"

        if dry_run:
            print("[DRY RUN]", cmd)
        else:
            os.system(cmd)

        print(f"==> Setting the password for {username}...")
        cmd = f"/bin/echo -ne '{password}\\n{password}' | /usr/bin/sudo /usr/bin/passwd {username}"

        if dry_run:
            print("[DRY RUN]", cmd)
        else:
            os.system(cmd)

        for group in groups:
            if group != '-':
                print(f"==> Assigning {username} to the {group} group...")
                cmd = f"/usr/sbin/adduser {username} {group}"

                if dry_run:
                    print("[DRY RUN]", cmd)
                else:
                    os.system(cmd)

if __name__ == '__main__':
    main()
