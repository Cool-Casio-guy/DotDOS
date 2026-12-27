#SPDX-License-Identifier: MIT

import time
import random
import shlex
import DotFS.fs as fs

current_disk = fs.Disk("Main Disk", "A")
FAST_BOOT = True

time.sleep(0.25)
print("DotDOS", end = "", flush=True)
time.sleep(3)
print(" kernel (build 0.0.1 - Python 3.12.2) [created Dec 9, updated Dec 18, 2026]")
print("Kernel compatibility with Python 3")
print("\nCopyright (C) 2026 Khoi Minh Truong")
print("""All Rights Reserved. This is free software and comes with ABSOLUTELY NO
WARRANTY; you can redistribute it and/or modify it under the terms of the
MIT License, provided the copyright and permission notices remain intact.
For more information, type ver -l or see the LICENSE file included with this software.""")
if FAST_BOOT == True:
    time.sleep(2)
else:
    time.sleep(random.randint(5, 7))
print("DotCMD version 0.0.1 [Dec 18, 2026 23:01:40]")
time.sleep(2)
print(" type HELP for support on commands and navigations")

while True:
    cmd_input = input("A:\\>")
    if not cmd_input.strip():
        continue
    else:
        parts = shlex.split(cmd_input)
        cmd = parts[0].lower()
        args = parts[1:]
        if cmd == "help":
            print("""Available commands:
LIST [-d|-f]: list files and folders
NEWDIR <name>: make a new directory
REDIR <name>: redirect to a directory or a disk
CREATE <name> or CREATE <name> <content>: create a new file (all file will be save as text file)
DEL <name> [-r]: delete a file or a directory
REN <name> <new name>: rename a file or a directory
VER [-l]: show the version
HELP: show commands
DSKRST: reset the disk
DSKINFO [-d]: show the current disk's info""")
#EDIT <name>: edit a file's content
        elif cmd == "list":
            if '-d' in args:
                print(current_disk.list_dir())
            elif '-f' in args:
                print(current_disk.list_files())
            elif not args:
                print(current_disk.list_all())
            else:
                print("Usage: LIST [-d|-f]")
        elif cmd == "ver":
            if '-l' in args:
                with open("LICENSE", "r") as l:
                    print(l.read())
            else: 
                print("DotCMD version 0.0.1 [Dec 18, 2026 23:01:40]")
        elif cmd == "newdir":
            if not args or len(args) > 1:
                print("Usage: NEWDIR <name>")
            else:
                print(current_disk.create_dir(args[0]))
        elif cmd == "create":
            if not args or len(args) > 2:
                print('''Usage: CREATE <name> or CREATE <name> <content>
                If you want to put spaces in, please put it in double quotation marks ("").
                In the enter content mode, you don't have to do it.''')
            elif len(args) == 1:
                con = input("Enter content: ")
                print(current_disk.create_file(args[0], con))
            else:
                print(current_disk.create_file(args[0], args[1]))
        elif cmd == "dskrst":
            choice = input("Do you want to reset disk? (y/n): ").lower()
            if choice == "y":
                print(current_disk.reset_disk())
            else:
                continue
        elif cmd == "del":
            if not args or len(args) > 2:
                print("Usage: DEL <name> [-r]")
            elif len(args) == 1:
                print(current_disk.delete(args[0]))
            elif len(args) == 2 and args[1] == "-r":
                print(current_disk.delete(args[0], True))
            else:
                print(f'No flag named "{args[1]}"')
        elif cmd == "dskinfo":
            if not args:
                print(current_disk)
            elif args[0] == "-d":
                print(current_disk.debug_info())
            else:
                print("Usage: DSKINFO [-d]")
        elif cmd == "ren":
            if not args or len(args) > 2 or len(args) < 2:
                print("Usage: REN <name> <new name>")
            else:
                print(current_disk.rename(args[0], args[1]))
        else:
            print(f'No command or file named "{cmd}" or/and not implemented yet')
