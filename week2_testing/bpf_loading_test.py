from bcc import BPF

program = """
int trace_execve(void *ctx)
{
    bpf_trace_printk("KernelGuard test\\n");
    return 0;
}
"""

b = BPF(text=program)

b.attach_tracepoint(
    tp="syscalls:sys_enter_execve",
    fn_name="trace_execve"
)

print("BPF program loaded successfully")
