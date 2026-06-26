#include "resource.h"

void resource_init(struct ResourceState *rs) {
    rs->front = 0;
    rs->rear = 0;
    rs->count = 0;
    rs->current = -1;
    rs->remaining = 0;
}

void resource_enqueue(struct ResourceState *rs, int proc_idx) {
    rs->queue[rs->rear] = proc_idx;
    rs->rear = (rs->rear + 1) % MAX_PROCESSES;
    rs->count++;
}

int resource_check_completion(struct ResourceState *rs) {
    if (rs->current != -1 && rs->remaining == 0) {
        int done = rs->current;
        rs->current = -1;
        return done;
    }
    return -1;
}

void resource_start_next(struct ResourceState *rs, struct Process procs[]) {
    if (rs->current == -1 && rs->count > 0) {
        rs->current = rs->queue[rs->front];
        rs->front = (rs->front + 1) % MAX_PROCESSES;
        rs->count--;
        rs->remaining = procs[rs->current].bursts[procs[rs->current].current_burst];
    }
}

void resource_tick(struct ResourceState *rs) {
    if (rs->current != -1) {
        rs->remaining--;
    }
}
