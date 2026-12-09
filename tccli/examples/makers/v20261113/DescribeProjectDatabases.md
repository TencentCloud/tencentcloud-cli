**Example 1: 查询项目绑定的数据库**

按绑定时间降序返回数据库，不含已删除的库。

Input: 

```
tccli makers DescribeProjectDatabases --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --ProjectId makers-cs*****dc
```

Output: 
```
{
    "Response": {
        "Databases": [
            {
                "BindingId": "pgbind-b3*****j7",
                "DatabaseId": "makers-d7*****a2",
                "Name": "app_data",
                "DisplayName": "Application data",
                "Status": "READY",
                "StorageOverLimit": false,
                "Alias": "MY_PG",
                "DataApiUrl": "https://*****.example.invalid/rest/v1"
            }
        ],
        "TotalCount": 1,
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

