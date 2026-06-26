#ifndef SRTN_H
#define SRTN_H

#include "process.h"

void srtn_schedule(struct Process procs[], int n, int quantum,
                   int gantt_cpu[], int gantt_r[], int *cpu_len, int *r_len);

#endif
