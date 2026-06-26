#include "srtn.h"
#include "resource.h"

void srtn_schedule(struct Process procs[], int n, int quantum,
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
        /* --- Check CPU burst completion --- */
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

        /* --- Check R completion --- */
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

        /* --- All processes done? --- */
        if (finished_count == n)
            break;

        /* --- New arrivals (prioritized over returning processes) --- */
        for (int i = 0; i < n; i++) {
            if (procs[i].arrival_time == t && !procs[i].finished) {
                procs[i].current_burst = 0;
                procs[i].remaining = procs[i].bursts[0];
                ready[ready_count++] = i;
            }
        }

        /* --- Process returning from R --- */
        if (from_r != -1) {
            ready[ready_count++] = from_r;
        }

        /* --- SRTN: pick shortest remaining from ready queue --- */
        int best = -1;
        int best_remaining = MAX_TIME + 1;
        for (int i = 0; i < ready_count; i++) {
            if (procs[ready[i]].remaining < best_remaining) {
                best_remaining = procs[ready[i]].remaining;
                best = i;
            }
        }

        if (best != -1) {
            if (cpu_current == -1) {
                cpu_current = ready[best];
                for (int i = best; i < ready_count - 1; i++)
                    ready[i] = ready[i + 1];
                ready_count--;
            } else if (procs[ready[best]].remaining < procs[cpu_current].remaining) {
                ready[ready_count++] = cpu_current;
                cpu_current = ready[best];
                for (int i = best; i < ready_count - 1; i++)
                    ready[i] = ready[i + 1];
                ready_count--;
            }
        }

        /* --- Resource: start next if idle --- */
        resource_start_next(&rs, procs);

        /* --- Record Gantt chart --- */
        gantt_cpu[t] = (cpu_current != -1) ? procs[cpu_current].id : 0;
        gantt_r[t] = (rs.current != -1) ? procs[rs.current].id : 0;

        /* --- Execute one tick --- */
        if (cpu_current != -1)
            procs[cpu_current].remaining--;
        resource_tick(&rs);

        t++;
    }

    /* --- Find last non-idle slot for each --- */
    *cpu_len = 0;
    *r_len = 0;
    for (int i = 0; i < t; i++) {
        if (gantt_cpu[i] != 0) *cpu_len = i + 1;
        if (gantt_r[i] != 0) *r_len = i + 1;
    }
}
