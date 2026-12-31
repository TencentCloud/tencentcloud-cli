**Example 1: 风险中心周期扫描计划列表**



Input: 

```
tccli csip DescribeRiskCenterScanPlans --cli-unfold-argument  \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "RequestId": "fe36cb56-6c97-442b-bfb7-9dfd04fe361d",
        "ScanPlans": [
            {
                "AssetCount": 2,
                "CreateAppID": 90000448058,
                "ExcludeAssetCount": 0,
                "ID": 1223,
                "ScanAssetType": 2,
                "ScanItem": "vul",
                "ScanModule": 2,
                "ScanPlanContent": "0 0 0 1 */1 * *",
                "ScanPlanName": "更新计划测试",
                "ScanPlanStatus": "enable",
                "ScanPlanTimezone": "Asia/Shanghai",
                "TargetAppIDCount": 1,
                "TaskCount": 0
            }
        ],
        "TotalCount": 8
    }
}
```

