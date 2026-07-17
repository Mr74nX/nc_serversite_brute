import os
import platform;
if platform.system().lower() == "linux":
  print("\033[38;5;156mWelcome to the serversite bruteforce Tool")
else:
  print("Os Not supported")
import brute
os.system("git pull")
os.system("clear")
print("\033[38;5;156m")
brute.main()
