**Example 1: 查询本地镜像扫描任务列表**



Input: 

```
tccli csip DescribeLocalImageScanTaskList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0
```

Output: 
```
{
    "Response": {
        "TaskList": [
            {
                "CancelReason": "",
                "CancelledImageCount": 0,
                "FailureImageCount": 0,
                "Id": 1101237,
                "IgnoredImageCount": 0,
                "Name": "手动扫描_20261204111041",
                "OwnerAccountName": "成*******1",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "ScanImageCount": 1,
                "ScanStartTime": "2026-12-04T11:10:41+08:00",
                "ScanType": [
                    "SECRET"
                ],
                "Status": "RUNNING",
                "SuccessImageCount": 0,
                "Target": {
                    "Images": [
                        "1091092"
                    ],
                    "Mode": "MANUAL"
                },
                "TimedScanConfigId": 0,
                "Timeout": 18000,
                "TriggerType": "MANUAL"
            }
        ],
        "TotalCount": 54,
        "RequestId": "740912f8-0e4d-41cd-a250-3d59dafdb092"
    }
}
```

