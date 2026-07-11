# Process Scheduling Simulator

Do an mon He Dieu Hanh: mo phong 4 thuat toan lap lich CPU voi 1 tai nguyen R.

## Build

```bash
make
# hoac thu cong:
gcc -Wall -Wextra -std=c99 -o scheduler src/*.c
```

## Chay chuong trinh

```bash
./scheduler <input> <output> <algorithm> [quantum]
```

| Algorithm | Thuat toan |
|-----------|------------|
| 1 | FCFS (First Come First Served) |
| 2 | RR (Round Robin), quantum mac dinh = 2 |
| 3 | SJF (Shortest Job First, non-preemptive) |
| 4 | SRTN (Shortest Remaining Time Next, preemptive) |

Vi du:

```bash
./scheduler tests/input/test1.txt out.txt 1
./scheduler tests/input/test1.txt out.txt 2 3
```

## Dinh dang input

```text
N
<arrival> <cpu> <r> <cpu>
<arrival> <cpu>
...
```

Moi process co mot arrival time, sau do la cac burst CPU/R xen ke. Process co the dung CPU va R nhieu lan.

## Dinh dang output

```text
1 1 1 2 2 3 _ 1 1
_ _ _ 1 1 1 _ _ _
```

Dòng 1 la Gantt chart CPU. Dong 2 la Gantt chart tai nguyen R. So la process id, dau `_` la idle.

## Test

```bash
cd tests
bash run_tests.sh
```

Neu dung Windows PowerShell:

```powershell
cd tests
.\run_tests.ps1
```

Neu PowerShell chan script do ExecutionPolicy:

```powershell
powershell -ExecutionPolicy Bypass -File .\run_tests.ps1
```

## Cau truc module

| File | Nguoi phu trach | Chuc nang |
|------|-----------------|-----------|
| process.h, main.c, parser.c, output.c | Huynh Hoan Phuc | Kien truc, I/O, dieu phoi |
| srtn.c | Huynh Hoan Phuc | Thuat toan SRTN |
| fcfs.c, resource.c | Tran Quang Son | FCFS va tai nguyen R |
| rr.c | Nguyen Phu Thinh | Round Robin |
| sjf.c | Pham Tuan Khanh | SJF |
| tests/ | Nguyen Chi Khanh | Bo test va kiem thu |

## Visualizer

Mo file `visualizer.html` bang trinh duyet de nhap input, chon thuat toan va xem Gantt chart truc quan.
