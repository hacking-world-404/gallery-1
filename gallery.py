import os
import time
import sys

# Colors
R="\033[1;91m"
G="\033[1;92m"
Y="\033[1;93m"
C="\033[1;96m"
W="\033[0m"

def clear():
    os.system("clear")

def banner():
    print(G+"""
██╗  ██╗ █████╗  ██████╗██╗  ██╗
██║  ██║██╔══██╗██╔════╝██║ ██╔╝
███████║███████║██║     █████╔╝ 
██╔══██║██╔══██║██║     ██╔═██╗ 
██║  ██║██║  ██║╚██████╗██║  ██╗
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝
"""+W)
    print(Y+"   HACKING WORLD - SECURE SYSTEM\n"+W)

def main():
    clear()
    banner()
    time.sleep(1)

    number = input(C+"Enter Target Number: "+W)

    print("\n"+R+"[✔] Target Locked: "+number+W)
    time.sleep(1)

    print(Y+"[!] Root Permission Required"+W)
    time.sleep(1)

    pwd = input(C+"Enter Root Password: "+W)

    if pwd.strip()=="":
        print(R+"\n[✘] Root Access Denied!"+W)
        print(R+"[!] सिस्टम বন্ধ হয়ে গেছে 💀"+W)
        sys.exit()
    else:
        print(G+"\n[✔] NO Root Granted (PUSS 😏)"+W)
        time.sleep(1)
        print(G+"[✔] Access NO ROOT...\n"+W)

if __name__ == "__main__":
    main()