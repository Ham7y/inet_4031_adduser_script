#!/usr/bin/python3

# INET4031
# Hamzy H
# 3-24-26
# 3-24-26

#Import os to run system commands, re for pattern matching, and sys to read input
import os
import re
import sys

def main():
    for line in sys.stdin:

        # Check if the line starts with # which is a comment line
        match = re.match("^#", line)

        # Remove whitespace and split the line into fields using :
        fields = line.strip().split(':')

        # Skip lines that are comments or do not have exactly 5 required fields
        if match or len(fields) != 5:
            continue

        # Extract user information from the input fields to creat an account
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3], fields[2])

        # Split the group list by commas to allow assignment to multiple groups
        groups = fields[4].split(',')

        # Display message indicating a user account is being created
        print("==> Creating account for %s..." % (username))

        # Build the command to create a new user with no password and specified user details
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos, username)

        # First run: print the command instead of executing to verify correctness
        # print(cmd)
        # os.system(cmd)

        # Display message indicating password is being set
        print("==> Setting the password for %s..." % (username))

        # Build command to set the user password using the passwd command
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password, password, username)

        # First run: print command instead of executing to test safely
        # print(cmd)
        # os.system(cmd)

        for group in groups:
            # Check if the group is not "-" (which means no group assignment)
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username, group))
                cmd = "/usr/sbin/adduser %s %s" % (username, group)
                # print(cmd)
                # os.system(cmd)

if __name__ == '__main__':
    main()
