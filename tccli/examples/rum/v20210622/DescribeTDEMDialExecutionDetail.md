**Example 1: 查询拨测批次详情**

按应用、任务、执行批次和时间范围查询单次拨测详情。此示例展示 Electron TCP 拨测的探测状态、丢包率和时延。

Input: 

```
tccli rum DescribeTDEMDialExecutionDetail --cli-unfold-argument  \
    --AppId 14 \
    --StartTime 1796224200000 \
    --EndTime 1796224800000 \
    --TaskId 24 \
    --TaskSessionId a695d5f2-08f2-4c8a-d41d-285431a068be
```

Output: 
```
{
    "Response": {
        "AppVersion": "1.0.0",
        "AvgDuration": 0.6,
        "Device": "Linux",
        "NetType": "",
        "Operator": "电信",
        "Os": "Mac OS X",
        "Platform": "electron",
        "Probes": [
            {
                "Avg": 0.6,
                "Domain": "dev.rumt-zh.com",
                "Loss": 0,
                "Max": 0.9,
                "Min": 0.3,
                "Operator": "电信",
                "PingSuccess": true,
                "Protocol": "tcp",
                "Received": 3,
                "Region": "广东",
                "Sent": 3,
                "Status": "ok",
                "TargetIp": "14.22.7.237"
            }
        ],
        "Region": "广东",
        "SessionId": "c212dd428195a6c1cb934fa8503b2739",
        "StartTime": 1796224211839,
        "Success": true,
        "TargetIps": [
            "14.22.7.237"
        ],
        "TaskId": "24",
        "TaskName": "中文 TEST Demo TCP · electron",
        "TaskSessionId": "a695d5f2-08f2-4c8a-d41d-285431a068be",
        "RequestId": "78d61501-06c5-46ac-ba64-1fe880bc91b9"
    }
}
```

