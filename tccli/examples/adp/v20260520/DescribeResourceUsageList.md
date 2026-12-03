**Example 1: 查询计费资源详情**



Input: 

```
tccli adp DescribeResourceUsageList --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "ResourceUsage": [
            {
                "ExpiringQuota": 0,
                "Quota": 150000,
                "ResourceType": 2,
                "Unit": 3,
                "Used": 0
            }
        ],
        "TotalCount": 11,
        "RequestId": "ad920cb5-9cf2-4161-940d-aaa621983223"
    }
}
```

