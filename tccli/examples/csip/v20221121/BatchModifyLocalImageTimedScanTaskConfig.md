**Example 1: 批量修改本地镜像定时扫描任务配置**



Input: 

```
tccli csip BatchModifyLocalImageTimedScanTaskConfig --cli-unfold-argument  \
    --Enable True \
    --Id 992161 \
    --MemberId mem-tencent-54213b157ddf7170 \
    --ScanType VIRUS \
    --Schedule.CycleDays 6 \
    --Schedule.CycleType MONTHLY \
    --Schedule.StartTime 14:20 \
    --Schedule.Timezone Asia/Shanghai \
    --Timeout 7200
```

Output: 
```
{
    "Response": {
        "RequestId": "4a7c9d26-cd59-44cc-855e-bfa39862abef"
    }
}
```

