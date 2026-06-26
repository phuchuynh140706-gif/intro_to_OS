/* STUB - To be implemented by Tran Quang Son */
#include "fcfs.h"
#include "resource.h"

void fcfs_schedule(struct Process procs[], int n, int quantum,
                   int gantt_cpu[], int gantt_r[], int *cpu_len, int *r_len) {
    (void)quantum;

    int ready[MAX_PROCESSES];
    int ready_count = 0;
    struct ResourceState rs;
    resource_init(&rs);

    int cpu_current = -1;
    int finished_count = 0;
    int t = 0;

    while (t < MAX_TIME) {
        if (cpu_current != -1 && procs[cpu_current].remaining == 0) {
            procs[cpu_current].current_burst++;
            if (procs[cpu_current].current_burst < procs[cpu_current].num_bursts) {
                resource_enqueue(&rs, cpu_current);
            } else {
                procs[cpu_current].finished = 1;
                finished_count++;
            }
            cpu_current = -1;
        }

        int from_r = resource_check_completion(&rs);
        if (from_r != -1) {
            procs[from_r].current_burst++;
            if (procs[from_r].current_burst < procs[from_r].num_bursts) {
                procs[from_r].remaining = procs[from_r].bursts[procs[from_r].current_burst];
            } else {
                procs[from_r].finished = 1;
                finished_count++;
                from_r = -1;
            }
        }

        if (finished_count == n)
            break;

        for (int i = 0; i < n; i++) {
            if (procs[i].arrival_time == t && !procs[i].finished) {
                procs[i].current_burst = 0;
                procs[i].remaining = procs[i].bursts[0];
                ready[ready_count++] = i;
            }
        }

        if (from_r != -1) {
            ready[ready_count++] = from_r;
        }

        /* FCFS: pick first in ready queue (no preemption) */
        if (cpu_current == -1 && ready_count > 0) {
            cpu_current = ready[0];
            for (int i = 0; i < ready_count - 1; i++)
                ready[i] = ready[i + 1];
            ready_count--;
        }

        resource_start_next(&rs, procs);

        gantt_cpu[t] = (cpu_current != -1) ? procs[cpu_current].id : 0;
        gantt_r[t] = (rs.current != -1) ? procs[rs.current].id : 0;

        if (cpu_current != -1)
            procs[cpu_current].remaining--;
        resource_tick(&rs);

        t++;
    }

    *cpu_len = 0;
    *r_len = 0;
    for (int i = 0; i < t; i++) {
        if (gantt_cpu[i] != 0) *cpu_len = i + 1;
        if (gantt_r[i] != 0) *r_len = i + 1;
    }
}
