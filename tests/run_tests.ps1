$cases = @(
    @("test1_fcfs", "input/test1.txt", 1, $null),
    @("test1_rr", "input/test1.txt", 2, $null),
    @("test1_sjf", "input/test1.txt", 3, $null),
    @("test1_srtn", "input/test1.txt", 4, $null),
    @("test2_fcfs", "input/test2.txt", 1, $null),
    @("test2_srtn", "input/test2.txt", 4, $null),
    @("test3_fcfs", "input/test3_single.txt", 1, $null),
    @("test4_sjf", "input/test4_cpuonly.txt", 3, $null),
    @("test4_srtn", "input/test4_cpuonly.txt", 4, $null),
    @("test5_rr", "input/test5_samearrival.txt", 2, 3)
)

$bin = "..\scheduler.exe"
$pass = 0
$fail = 0

foreach ($case in $cases) {
    $name = $case[0]
    $inputFile = $case[1]
    $algorithm = $case[2]
    $quantum = $case[3]
    $outputFile = "tmp_$name.txt"
    $expectedFile = "expected\$name.txt"

    if ($null -eq $quantum) {
        & $bin $inputFile $outputFile $algorithm | Out-Null
    } else {
        & $bin $inputFile $outputFile $algorithm $quantum | Out-Null
    }

    $actual = (Get-Content $outputFile -Raw).TrimEnd("`r", "`n")
    $expected = (Get-Content $expectedFile -Raw).TrimEnd("`r", "`n")

    if ($actual -eq $expected) {
        Write-Output "[PASS] $name"
        $pass++
    } else {
        Write-Output "[FAIL] $name"
        Write-Output "  --- expected ---"
        Get-Content $expectedFile
        Write-Output "  --- got ---"
        Get-Content $outputFile
        $fail++
    }

    Remove-Item $outputFile -Force
}

Write-Output ""
Write-Output "===================="
Write-Output "PASS: $pass  FAIL: $fail"
Write-Output "===================="

if ($fail -gt 0) {
    exit 1
}
