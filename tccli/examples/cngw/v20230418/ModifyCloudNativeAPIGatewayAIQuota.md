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

**Example 3: 修改AI网关配额的月末结转配置**

消费者修改全部模型服务配额的月末结转开关和月末结转额度上限

Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayAIQuota --cli-unfold-argument  \
    --CacheHitStat Full \
    --Enabled True \
    --ExceedAction Reject \
    --GatewayId gateway-5e877ccd \
    --Id 66534b0d-d605-4c27-aec7-43a30c7e4312 \
    --PeriodUnit Month \
    --QuotaCarryOverEnabled True \
    --QuotaCarryOverLimit 100 \
    --QuotaLimit 800 \
    --QuotaType TotalToken \
    --Scope All \
    --SubResourceType ModelService
```

Output: 
```
{
    "Response": {
        "Result": {
            "Success": true,
            "SourceChanged": false
        },
        "RequestId": "020e0d80-3958-474b-b03e-4ab279286add"
    }
}
```

