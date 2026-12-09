**Example 1: 建库并绑定项目**

在广州创建数据库，库就绪后绑定项目。

Input: 

```
tccli makers CreateDatabase --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --Name app_data \
    --DatabaseRegion ap-guangzhou \
    --ProjectId makers-p2*****q9 \
    --Alias MY_PG \
    --DisplayName Application data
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
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

