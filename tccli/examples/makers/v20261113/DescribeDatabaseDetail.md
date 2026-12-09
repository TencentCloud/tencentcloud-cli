**Example 1: 查询数据库详情**

查询单个数据库及可用的实际磁盘用量。

Input: 

```
tccli makers DescribeDatabaseDetail --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --DatabaseId makers-kb*****xk
```

Output: 
```
{
    "Response": {
        "DatabaseId": "makers-kb*****xk",
        "Name": "app_data",
        "DisplayName": "Application data",
        "Plan": "plan-free",
        "Region": "ap-guangzhou",
        "ZoneId": "zone-sd*****se23",
        "Status": "READY",
        "FailureCode": null,
        "StorageOverLimit": false,
        "DataApiHost": "*****.example.invalid",
        "DataApiUrl": "https://*****.example.invalid/rest/v1",
        "PublishableKey": "pk_*****",
        "CreatedOn": "2025-01-15T08:00:00.000Z",
        "ModifiedOn": "2025-01-15T08:00:00.000Z",
        "StorageUsedBytes": 8192,
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

