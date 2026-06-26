#include "process.h"
#include <string.h>

void process_copy(struct Process dest[], struct Process src[], int n) {
    memcpy(dest, src, sizeof(struct Process) * n);
}
