**Example 1: 查询日志库列表**

查询当前账号全部站点下的日志库列表，分页展示，本次查询第 1 页前 20 条。

Input: 

```
tccli teo DescribeLogStores --cli-unfold-argument  \
    --ZoneIds * \
    --Limit 20 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "LogStores": [
            {
                "Area": "overseas",
                "CreateTime": "2026-11-03T11:10:51Z",
                "DataSources": [
                    {
                        "RealtimeLogDeliveryTaskId": "c1594971-849a-46db-ac4e-01ba207ac5d3",
                        "ZoneId": "zone-3qcox8or8ccl"
                    }
                ],
                "LogStoreId": "c1594971-849a-46db-ac4e-01ba207ac5d3",
                "LogType": "web-attack",
                "RetentionDays": 183,
                "UpdateTime": "2026-11-03T11:10:51Z",
                "UsedStorageSize": 7666535,
                "ZoneId": "zone-3qcox8or8ccl"
            }
        ],
        "TotalCount": 5,
        "RequestId": "6b47fa6d-b771-4363-8975-0a951acfb98a"
    }
}
```

