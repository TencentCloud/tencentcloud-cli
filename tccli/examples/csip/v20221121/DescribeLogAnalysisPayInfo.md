**Example 1: 查询日志分析权益信息**



Input: 

```
tccli csip DescribeLogAnalysisPayInfo --cli-unfold-argument  \
    --MemberId mem-********************4624
```

Output: 
```
{
    "Response": {
        "AppID": 260083796,
        "Uin": "700002365149",
        "NickName": "多账号-管理员",
        "LogIngestion": 1000,
        "LogStorage": 1000,
        "UsedLogStorage": 0,
        "BeginTime": "2026-08-01 00:00:00",
        "EndTime": "2026-08-31 23:59:59",
        "TimeNow": "2026-08-20 13:00:00",
        "IsSelfBuy": 1,
        "IsShareToOther": 2,
        "BetaEndTime": "",
        "Items": [
            {
                "ItemType": "paid",
                "LogStorage": 1000,
                "LogIngestion": 1000,
                "BeginTime": "2026-08-01 00:00:00",
                "EndTime": "2026-08-31 23:59:59",
                "OrderStatus": 1,
                "PayMode": 1,
                "AutoRenew": 0,
                "TimeSpan": 1,
                "TimeUnit": "m",
                "ResourceId": "loganalysis-a1b2c3d4"
            }
        ],
        "RequestId": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    }
}
```

