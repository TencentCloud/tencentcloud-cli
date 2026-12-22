**Example 1: 获取用户网络扫描购买配额信息**



Input: 

```
tccli csip DescribeNetScanQuotaInfo --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "UserInfo": {
            "AccountType": 1,
            "AppID": 201010007,
            "CostQuota": 0,
            "PayType": 1,
            "Providers": [
                "tencent"
            ],
            "QuotaFlushTime": "",
            "QuotaFlushType": "",
            "QuotaSource": 1,
            "ShareFromAppID": 0,
            "ShareFromUser": "",
            "TotalQuota": 0
        },
        "RequestId": "783c20c6-9c41-47ca-bbf4-cfe5d29509fd"
    }
}
```

