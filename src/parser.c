#include "parser.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int parser_read_input(const char *filename, struct Process procs[], int *n) {
    FILE *fp = fopen(filename, "r");
    if (!fp) {
        fprintf(stderr, "Error: Cannot open input file '%s'\n", filename);
        return -1;
    }

    if (fscanf(fp, "%d", n) != 1 || *n <= 0 || *n > MAX_PROCESSES) {
        fprintf(stderr, "Error: Invalid number of processes\n");
        fclose(fp);
        return -1;
    }

    char line[1024];
    fgets(line, sizeof(line), fp);

    for (int i = 0; i < *n; i++) {
        if (!fgets(line, sizeof(line), fp)) {
            fprintf(stderr, "Error: Missing data for process %d\n", i + 1);
            fclose(fp);
            return -1;
        }

        procs[i].id = i + 1;
        procs[i].current_burst = 0;
        procs[i].remaining = 0;
        procs[i].finished = 0;
        procs[i].num_bursts = 0;

        char *token = strtok(line, " \t\n\r");
        if (!token) {
            fprintf(stderr, "Error: Empty line for process %d\n", i + 1);
            fclose(fp);
            return -1;
        }
        procs[i].arrival_time = atoi(token);

        while ((token = strtok(NULL, " \t\n\r")) != NULL) {
            if (procs[i].num_bursts >= MAX_BURSTS) {
                fprintf(stderr, "Error: Too many bursts for process %d\n", i + 1);
                fclose(fp);
                return -1;
            }
            procs[i].bursts[procs[i].num_bursts++] = atoi(token);
        }

        if (procs[i].num_bursts == 0) {
            fprintf(stderr, "Error: No burst data for process %d\n", i + 1);
            fclose(fp);
            return -1;
        }
    }

    fclose(fp);
    return 0;
}
