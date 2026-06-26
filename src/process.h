#ifndef PROCESS_H
#define PROCESS_H

#define MAX_PROCESSES 100
#define MAX_BURSTS 50
#define MAX_TIME 10000

struct Process {
    int id;
    int arrival_time;
    int bursts[MAX_BURSTS];
    int num_bursts;
    int current_burst;
    int remaining;
    int finished;
};

void process_copy(struct Process dest[], struct Process src[], int n);

#endif
