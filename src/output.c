#include "output.h"
#include <stdio.h>

int output_write(const char *filename, int gantt_cpu[], int cpu_len, int gantt_r[], int r_len) {
    FILE *fp = fopen(filename, "w");
    if (!fp) {
        fprintf(stderr, "Error: Cannot open output file '%s'\n", filename);
        return -1;
    }

    for (int i = 0; i < cpu_len; i++) {
        if (i > 0) fprintf(fp, " ");
        if (gantt_cpu[i] == 0)
            fprintf(fp, "_");
        else
            fprintf(fp, "%d", gantt_cpu[i]);
    }
    fprintf(fp, "\n");

    for (int i = 0; i < r_len; i++) {
        if (i > 0) fprintf(fp, " ");
        if (gantt_r[i] == 0)
            fprintf(fp, "_");
        else
            fprintf(fp, "%d", gantt_r[i]);
    }
    if (r_len > 0) fprintf(fp, "\n");

    fclose(fp);
    return 0;
}
