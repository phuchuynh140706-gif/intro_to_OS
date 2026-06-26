#!/bin/bash
# Test runner - so sanh output voi expected
# Tac gia: Nguyen Chi Khanh

BIN=../scheduler
PASS=0
FAIL=0

run() {
    local name=$1 input=$2 algo=$3 quantum=$4
    local out="/tmp/out_${name}.txt"
    local exp="expected/${name}.txt"
    $BIN "$input" "$out" "$algo" $quantum > /dev/null 2>&1
    if [ -f "$exp" ]; then
        if diff -q "$out" "$exp" > /dev/null; then
            echo "[PASS] $name"
            PASS=$((PASS+1))
        else
            echo "[FAIL] $name"
            echo "  --- expected ---"; cat "$exp"
            echo "  --- got ---";      cat "$out"
            FAIL=$((FAIL+1))
        fi
    else
        echo "[GEN]  $name -> $exp"
        cp "$out" "$exp"
    fi
}

run "test1_fcfs" "input/test1.txt"            1
run "test1_rr"   "input/test1.txt"            2
run "test1_sjf"  "input/test1.txt"            3
run "test1_srtn" "input/test1.txt"            4
run "test2_fcfs" "input/test2.txt"            1
run "test2_srtn" "input/test2.txt"            4
run "test3_fcfs" "input/test3_single.txt"     1
run "test4_sjf"  "input/test4_cpuonly.txt"    3
run "test4_srtn" "input/test4_cpuonly.txt"    4
run "test5_rr"   "input/test5_samearrival.txt" 2 3

echo ""
echo "===================="
echo "PASS: $PASS  FAIL: $FAIL"
echo "===================="
