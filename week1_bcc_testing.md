KernelGuard – Week 1 BCC Installation and Testing

1. BCC Installation

BCC (BPF Compiler Collection) was installed in the Ubuntu WSL2 environment.

2. Required Packages

- bpfcc-tools
- python3-bpfcc

3. Installation Verification

- Checked the BCC Python package.
- Verified the execsnoop-bpfcc command.
- Successfully launched the process monitoring tool.

4. Process Monitoring Test

- Tool: execsnoop-bpfcc
- Test process: KernelGuard_Test
- Result: Process execution event observed with PID.
- Status: PASS

5. Conclusion

BCC installation and preliminary process monitoring were verified successfully. This testing prepares the environment for further KernelGuard development.
6. Additional BCC Verification

- Verified execsnoop-bpfcc executable path.
- Successfully launched BCC process monitoring.
- Observed process execution events.
- PID and PPID columns displayed.
- Monitoring tool verification: PASS
