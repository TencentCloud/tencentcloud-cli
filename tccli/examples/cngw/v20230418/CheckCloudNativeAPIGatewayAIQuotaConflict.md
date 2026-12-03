**Example 1: 检查配额是否存在唯一性冲突**

新建或编辑单个配额的时候，检查所提交的配额与已存在的相同子资源配额是否存在唯一性冲突

Input: 

```
tccli cngw CheckCloudNativeAPIGatewayAIQuotaConflict --cli-unfold-argument  \
    --GatewayId gateway-01f976d0 \
    --ResourceType Consumer \
    --ResourceId 6353c1c3-296b-4572-8669-6bec7d4273b8 \
    --QuotaType RequestCount \
    --PeriodUnit Day
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "94270342-808e-428f-a8cf-6f1904f760a9"
    }
}
```

