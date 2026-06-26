#ifndef FCFS_H
#define FCFS_H

#include "process.h"

void fcfs_schedule(struct Process procs[], int n, int quantum,
                   int gantt_cpu[], int gantt_r[], int *cpu_len, int *r_len);

#endif
