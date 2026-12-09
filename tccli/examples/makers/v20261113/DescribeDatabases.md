**Example 1: 查询数据库列表**



Input: 

```
tccli makers DescribeDatabases --cli-unfold-argument  \
    --ZoneId zone-example
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "Databases": [
            {
                "DatabaseId": "makers-ab12cd34",
                "Name": "main",
                "DisplayName": "主库",
                "Plan": "plan-free",
                "Region": "ap-guangzhou",
                "ZoneId": "zone-example",
                "Status": "READY",
                "FailureCode": "",
                "StorageOverLimit": false,
                "DataApiHost": "makers-ab12cd34.ap-guangzhou.pg.edgeone.site",
                "DataApiUrl": "https://makers-ab12cd34.ap-guangzhou.pg.edgeone.site/rest/v1",
                "PublishableKey": "pk_example",
                "CreatedOn": "2026-09-08T01:00:00.000Z",
                "ModifiedOn": "2026-09-08T01:00:05.000Z"
            }
        ],
        "RequestId": "00000000-0000-0000-0000-000000000000"
    }
}
```

