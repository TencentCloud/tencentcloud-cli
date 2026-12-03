**Example 1: 查询拨测执行记录**

按应用、任务和时间范围分页查询拨测执行记录。此示例返回一条 Electron TCP 拨测执行。

Input: 

```
tccli rum DescribeTDEMDialExecutionList --cli-unfold-argument  \
    --AppId 14 \
    --StartTime 1796224200000 \
    --EndTime 1796224800000 \
    --TaskId 24 \
    --Limit 20 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "ExecutionSet": [
            {
                "AppVersion": "1.0.0",
                "AvgDuration": 0.6,
                "Device": "Linux",
                "HasMTR": false,
                "NetType": "",
                "Operator": "电信",
                "Os": "Mac OS X",
                "Platform": "electron",
                "Region": "广东",
                "SessionId": "c212dd428195a6c1cb934fa8503b2739",
                "StartTime": 1796224211839,
                "Success": true,
                "TargetIpGeo": [
                    {
                        "Ip": "14.22.7.237",
                        "Operator": "电信",
                        "Region": "广东"
                    }
                ],
                "TargetIps": [
                    "14.22.7.237"
                ],
                "TaskId": "24",
                "TaskName": "中文 TEST Demo TCP · electron",
                "TaskSessionId": "a695d5f2-08f2-4c8a-d41d-285431a068be"
            }
        ],
        "TotalCount": 1,
        "RequestId": "f540fc95-3777-4cf1-8fd9-3c67b951d448"
    }
}
```

