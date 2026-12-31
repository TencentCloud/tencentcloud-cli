**Example 1: 创建本地镜像扫描任务配置**



Input: 

```
tccli csip CreateLocalImageTimedScanTaskConfig --cli-unfold-argument  \
    --Enable True \
    --MemberId mem-tencent-54213b157ddf7170 \
    --Name 管****************t_20261203_205720 \
    --ScanType VUL \
    --Schedule.CycleType DAILY \
    --Schedule.StartTime 20:57 \
    --Schedule.Timezone Asia/Shanghai \
    --Target.Mode ALL \
    --Timeout 18000
```

Output: 
```
{
    "Response": {
        "RequestId": "34197950-d9b6-48b7-a283-e75f63a6b889"
    }
}
```

