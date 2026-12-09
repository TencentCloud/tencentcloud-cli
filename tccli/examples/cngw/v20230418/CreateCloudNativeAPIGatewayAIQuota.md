**Example 1: 创建AI网关配额**

全部模型纬度的配额规则，并支持超量百分比的设置

Input: 

```
tccli cngw CreateCloudNativeAPIGatewayAIQuota --cli-unfold-argument  \
    --GatewayId gateway-a1dbcacf \
    --ResourceType Consumer \
    --ResourceId fd2fc7a2-badb-4508-8080-4e416ba42225 \
    --QuotaType TotalToken \
    --PeriodUnit Day \
    --Enabled True \
    --QuotaLimit 100 \
    --ExceedAction AllowOverage \
    --CacheHitStat Full \
    --SetExceedPercentage True \
    --ExceedPercentage 20
```

Output: 
```
{
    "Response": {
        "Result": {
            "ID": "e86e1da8-9009-48a6-8536-dc2f0f7772a8",
            "Success": true
        },
        "RequestId": "08cd107d-0a48-4afe-a208-6e72e1b4ac53"
    }
}
```

**Example 2: 创建AI网关配额，支持指定模型服务的配额规则配置**

为消费者配置有授权的指定模型服务的配额规则

Input: 

```
tccli cngw CreateCloudNativeAPIGatewayAIQuota --cli-unfold-argument  \
    --GatewayId gateway-a1dbcacf \
    --ResourceType Consumer \
    --ResourceId fd2fc7a2-badb-4508-8080-4e416ba42225 \
    --QuotaType RequestCount \
    --PeriodUnit Day \
    --Enabled True \
    --QuotaLimit 0 \
    --ExceedAction Reject \
    --CacheHitStat Full \
    --Scope Specified \
    --SubResourceType ModelService \
    --SubResources.0.SubResourceId ae6ecdc754e34ef59718f3160b8e664b \
    --SubResources.0.QuotaLimit 10
```

Output: 
```
{
    "Response": {
        "Result": {
            "ID": "d4160abf-c0c3-460f-aecc-cc448acc344e",
            "Success": true
        },
        "RequestId": "a6c39168-6167-4038-b593-fe3e7fea654e"
    }
}
```

**Example 3: 创建AI网关配额，消费者支持全部模型服务的月度配额结转配置**

消费者创建全部模型服务配额时，开启月末结转功能并设置月末结转额度上限

Input: 

```
tccli cngw CreateCloudNativeAPIGatewayAIQuota --cli-unfold-argument  \
    --GatewayId gateway-9457e787 \
    --ResourceType Consumer \
    --ResourceId 3235db64-91eb-4222-a5df-66de456ad22f \
    --Scope All \
    --SubResourceType ModelService \
    --QuotaType RequestCount \
    --PeriodUnit Month \
    --QuotaLimit 150 \
    --Enabled True \
    --QuotaCarryOverEnabled True \
    --QuotaCarryOverLimit 50
```

Output: 
```
{
    "Response": {
        "Result": {
            "Success": true,
            "ID": "5bab1241-9d6b-431c-abdb-d493a6e948ab"
        },
        "RequestId": "399c1c87-3f28-41f0-8066-0a2afac35ac2"
    }
}
```

