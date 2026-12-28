**Example 1: 查看本地镜像定时扫描任务配置**



Input: 

```
tccli csip DescribeLocalImageTimedScanTaskConfig --cli-unfold-argument  \
    --Filter.Filters.0.Name Enable \
    --Filter.Filters.0.OperatorType 7 \
    --Filter.Filters.0.Values true \
    --Filter.Limit 1
```

Output: 
```
{
    "Response": {
        "TaskInfo": [
            {
                "CreateTime": "2026-12-04T19:32:31+08:00",
                "Enable": true,
                "Id": 992321,
                "Name": "管****************t_20261204_193220",
                "OwnerAccountName": "管****************t",
                "OwnerAppId": 260199972,
                "OwnerUin": "700002653567",
                "ScanType": [
                    "VUL"
                ],
                "Schedule": {
                    "CycleDays": [
                        1
                    ],
                    "CycleType": "MONTHLY",
                    "StartTime": "19:32",
                    "Timezone": "Asia/Shanghai"
                },
                "Target": {
                    "Mode": "ALL"
                },
                "Timeout": 18000,
                "UpdateTime": "2026-12-04T19:32:31+08:00"
            }
        ],
        "TotalCount": 5,
        "RequestId": "94b88e58-ef47-48cc-97a8-da3f239c03ea"
    }
}
```

