**Example 1: 获取审计支付信息**



Input: 

```
tccli csip DescribeCosAuditPayInfo --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "CosAuditPayInfo": {
            "AppId": 1234567890,
            "AutoRenew": 0,
            "BeginTime": "2032-07-27 17:27:13",
            "BetaEndTime": "2032-07-27 17:27:13",
            "EndTime": "2032-07-27 17:27:13",
            "IsSelfBuy": 1,
            "IsShareToOther": 1,
            "BucketNum": 358,
            "NickName": "示例账号",
            "OrderStatus": 1,
            "PayMode": 1,
            "ResourceId": "cos-audit-xxxxxxxx",
            "TimeNow": "2032-07-27 17:27:13",
            "TimeSpan": 1,
            "TimeUnit": "m",
            "Uin": "100000000001"
        },
        "RequestId": "68d816ed-cf60-427f-b38a-8ac2a10a0acd"
    }
}
```

