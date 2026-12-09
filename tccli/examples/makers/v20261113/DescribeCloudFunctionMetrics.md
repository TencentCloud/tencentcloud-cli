**Example 1: 查询云函数与 Agent 时序指标**



Input: 

```
tccli makers DescribeCloudFunctionMetrics --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --StartTime 2026-12-08T00:00:00+08:00 \
    --EndTime 2026-12-09T19:00:00+08:00 \
    --Interval hour \
    --Metrics request_count \
    --ProjectId makers-******vmdfmg \
    --ProjectType cloud_function \
    --Env Production
```

Output: 
```
{
    "Response": {
        "Data": {
            "EndTime": 1796814000000,
            "Interval": "hour",
            "ProjectType": "cloud_function",
            "Scope": {
                "AppId": "1374***487",
                "ProjectId": "makers-******vmdfmg",
                "ZoneId": "zone-3******04hz8"
            },
            "Series": {
                "Duration": [
                    {
                        "Avg": null,
                        "Max": 0,
                        "Ts": 1796659200000
                    }
                ],
                "ErrorRate": [
                    {
                        "ErrorCount": 0,
                        "ErrorRate": 0,
                        "TotalCount": 0,
                        "Ts": 1796659200000
                    }
                ],
                "MemDuration": [
                    {
                        "GbSeconds": 0,
                        "Sum": 0,
                        "Ts": 1796659200000
                    }
                ],
                "MemUsage": [
                    {
                        "Avg": null,
                        "Max": 0,
                        "Ts": 1796659200000
                    }
                ],
                "PathTop": [],
                "RequestCount": [
                    {
                        "Ts": 1796659200000,
                        "Value": 0
                    }
                ],
                "StatusCode": [
                    {
                        "Code2xx": 0,
                        "Code3xx": 0,
                        "Code4xx": 0,
                        "Code5xx": 0,
                        "Ts": 1796659200000
                    }
                ]
            },
            "Site": "mainland",
            "StartTime": 1796659200000
        },
        "RequestId": "0a470e49-2655-4ece-9cf8-c3f7572c7ba0"
    }
}
```

