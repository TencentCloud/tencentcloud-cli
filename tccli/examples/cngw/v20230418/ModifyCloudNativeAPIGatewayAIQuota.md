**Example 1: 修改AI网关配额**



Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayAIQuota --cli-unfold-argument  \
    --GatewayId gateway-4a133c03 \
    --Id c4db7b5c-6de3-4597-a03f-b3ee9de5be2d \
    --QuotaType RequestCount \
    --PeriodUnit Day \
    --QuotaLimit 10 \
    --Enabled True
```

Output: 
```
{
    "Response": {
        "RequestId": "73c4a476-f2b8-4a8f-8312-f51cb886a232"
    }
}
```

**Example 2: 修改AI网关配额指定子资源的配额信息**



Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayAIQuota --cli-unfold-argument  \
    --GatewayId gateway-a1dbcacf \
    --Id f029162c-a7aa-450b-95a9-fb9431d99dbd \
    --QuotaType TotalToken \
    --PeriodUnit Day \
    --QuotaLimit 0 \
    --Enabled True \
    --ExceedAction Reject \
    --CacheHitStat Full \
    --Scope Specified \
    --SubResourceType ModelService \
    --SubResources.0.SubResourceId ae6ecdc754e34ef59718f3160b8e664b \
    --SubResources.0.QuotaLimit 30
```

Output: 
```
{
    "Response": {
        "Result": {
            "SourceChanged": false,
            "Success": true
        },
        "RequestId": "60a47df3-979d-4e93-9bb3-ca7976540194"
    }
}
```

