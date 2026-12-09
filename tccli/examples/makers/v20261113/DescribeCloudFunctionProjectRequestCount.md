**Example 1: 查询各项目云函数与 Agent 请求数**



Input: 

```
tccli makers DescribeCloudFunctionProjectRequestCount --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --StartTime 2026-12-08T00:00:00+08:00 \
    --EndTime 2026-12-09T19:00:00+08:00 \
    --ProjectType cloud_function
```

Output: 
```
{
    "Response": {
        "Data": {
            "EndTime": 1796814000000,
            "Items": [],
            "Scope": {
                "AppId": "1374***487",
                "ProjectType": "cloud_function",
                "ZoneId": "zone-3******04hz8"
            },
            "Site": "mainland",
            "StartTime": 1796659200000
        },
        "RequestId": "192c2f22-5646-4c78-a2e1-e5d5d4ad8ccd"
    }
}
```

