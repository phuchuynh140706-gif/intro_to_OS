# Process Scheduling Simulator

Đồ án môn Hệ Điều Hành — mô phỏng 4 thuật toán lập lịch CPU với 1 tài nguyên R.

## Build

```bash
make
# hoặc thủ công:
gcc -Wall -Wextra -std=c99 -o scheduler src/*.c
```

## Chạy

```bash
./scheduler <input> <output> <algorithm> [quantum]
```

| algorithm | Thuật toán |
|-----------|-----------|
| 1 | FCFS (First Come First Served) |
| 2 | RR (Round Robin) — quantum mặc định = 2 |
| 3 | SJF (Shortest Job First, non-preemptive) |
| 4 | SRTN (Shortest Remaining Time Next, preemptive) |

Ví dụ:
```bash
./scheduler tests/input/test1.txt out.txt 1      # FCFS
./scheduler tests/input/test1.txt out.txt 2 3    # RR, quantum=3
```

## Định dạng Input

```
N                          <- số process
<arrival> <cpu> <r> <cpu>  <- process 1: thời điểm đến, rồi các burst CPU/R xen kẽ
<arrival> <cpu>            <- process 2
...
```

## Định dạng Output

```
1 1 1 2 2 3 _ 1 1     <- Gantt chart CPU (số = process id, _ = idle)
_ _ _ 1 1 1 _ _ _     <- Gantt chart tài nguyên R
```

## Test

```bash
cd tests && bash run_tests.sh
```

## Cấu trúc module

| File | Người phụ trách | Chức năng |
|------|-----------------|-----------|
| process.h, main.c, parser.c, output.c | Huỳnh Hoàn Phúc | Kiến trúc, I/O, điều phối |
| srtn.c | Huỳnh Hoàn Phúc | Thuật toán SRTN |
| fcfs.c, resource.c | Trần Quang Sơn | Thuật toán FCFS + tài nguyên R |
| rr.c | Nguyễn Phú Thịnh | Thuật toán Round Robin |
| sjf.c | Phạm Tuấn Khanh | Thuật toán SJF |
| tests/ | Nguyễn Chí Khanh | Bộ test + kiểm thử |
