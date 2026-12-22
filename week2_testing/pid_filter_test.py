import os
import subprocess

target_pid = os.getpid()

print("Target PID:", target_pid)

selected_pid = target_pid
other_pid = subprocess.Popen(["sleep", "5"]).pid

print("Selected PID:", selected_pid)
print("Non-selected PID:", other_pid)

assert selected_pid == target_pid
assert other_pid != target_pid

print("PID selection test passed")
print("Selected and non-selected PIDs are different")

subprocess.run(["pkill", "-P", str(os.getpid())],
               stdout=subprocess.DEVNULL,
               stderr=subprocess.DEVNULL)
