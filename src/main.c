#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "process.h"
#include "parser.h"
#include "output.h"
#include "fcfs.h"
#include "rr.h"
#include "sjf.h"
#include "srtn.h"

static void print_usage(const char *prog) {
    fprintf(stderr, "Usage: %s <input> <output> <algorithm> [quantum]\n", prog);
    fprintf(stderr, "  algorithm: 1=FCFS, 2=RR, 3=SJF, 4=SRTN\n");
    fprintf(stderr, "  quantum:   optional, for RR only (default=2)\n");
}

int main(int argc, char *argv[]) {
    if (argc < 4 || argc > 5) {
        print_usage(argv[0]);
        return 1;
    }

    const char *input_file = argv[1];
    const char *output_file = argv[2];
    int algorithm = atoi(argv[3]);
    int quantum = 2;

    if (algorithm < 1 || algorithm > 4) {
        fprintf(stderr, "Error: Algorithm must be 1-4\n");
        print_usage(argv[0]);
        return 1;
    }

    if (argc == 5) {
        quantum = atoi(argv[4]);
        if (quantum <= 0) {
            fprintf(stderr, "Error: Quantum must be positive\n");
            return 1;
        }
    }

    struct Process procs_original[MAX_PROCESSES];
    int n = 0;

    if (parser_read_input(input_file, procs_original, &n) != 0)
        return 1;

    struct Process procs[MAX_PROCESSES];
    process_copy(procs, procs_original, n);

    int gantt_cpu[MAX_TIME] = {0};
    int gantt_r[MAX_TIME] = {0};
    int cpu_len = 0, r_len = 0;

    const char *algo_names[] = {"", "FCFS", "RR", "SJF", "SRTN"};

    switch (algorithm) {
        case 1: fcfs_schedule(procs, n, quantum, gantt_cpu, gantt_r, &cpu_len, &r_len); break;
        case 2: rr_schedule(procs, n, quantum, gantt_cpu, gantt_r, &cpu_len, &r_len);   break;
        case 3: sjf_schedule(procs, n, quantum, gantt_cpu, gantt_r, &cpu_len, &r_len);  break;
        case 4: srtn_schedule(procs, n, quantum, gantt_cpu, gantt_r, &cpu_len, &r_len); break;
    }

    printf("Algorithm: %s\n", algo_names[algorithm]);
    if (algorithm == 2)
        printf("Quantum: %d\n", quantum);
    printf("Processes: %d\n", n);

    printf("\nCPU: ");
    for (int i = 0; i < cpu_len; i++) {
        if (i > 0) printf(" ");
        if (gantt_cpu[i] == 0) printf("_");
        else printf("%d", gantt_cpu[i]);
    }
    printf("\n");

    printf("R:   ");
    for (int i = 0; i < r_len; i++) {
        if (i > 0) printf(" ");
        if (gantt_r[i] == 0) printf("_");
        else printf("%d", gantt_r[i]);
    }
    printf("\n");

    if (output_write(output_file, gantt_cpu, cpu_len, gantt_r, r_len) != 0)
        return 1;

    printf("\nOutput written to '%s'\n", output_file);
    return 0;
}
