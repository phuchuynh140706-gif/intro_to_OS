#ifndef RESOURCE_H
#define RESOURCE_H

#include "process.h"

struct ResourceState {
    int queue[MAX_PROCESSES];
    int front;
    int rear;
    int count;
    int current;
    int remaining;
};

void resource_init(struct ResourceState *rs);
void resource_enqueue(struct ResourceState *rs, int proc_idx);
int resource_check_completion(struct ResourceState *rs);
void resource_start_next(struct ResourceState *rs, struct Process procs[]);
void resource_tick(struct ResourceState *rs);

#endif
