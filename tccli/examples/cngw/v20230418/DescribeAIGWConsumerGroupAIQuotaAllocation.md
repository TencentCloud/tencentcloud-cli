**Example 1: 无有效配额祖先，申请额度无上级限制**



Input: 

```
tccli cngw DescribeAIGWConsumerGroupAIQuotaAllocation --cli-unfold-argument  \
    --GatewayId gateway-example \
    --ConsumerGroupId 00000000-0000-4000-8000-000000000012 \
    --QuotaType TotalToken \
    --PeriodUnit Month
```

Output: 
```
{
    "Response": {
        "Result": {
            "AllocatedQuota": 200
        },
        "RequestId": "00000000-0000-0000-0000-000000000001"
    }
}
```

**Example 2: 查询消费者组配额分配建议**



Input: 

```
tccli cngw DescribeAIGWConsumerGroupAIQuotaAllocation --cli-unfold-argument  \
    --GatewayId gateway-example \
    --ConsumerGroupId 00000000-0000-4000-8000-000000000012 \
    --QuotaType TotalToken \
    --PeriodUnit Month
```

Output: 
```
{
    "Response": {
        "Result": {
            "AllocatedQuota": 200,
            "SuggestedQuotaLimit": 500
        },
        "RequestId": "00000000-0000-0000-0000-000000000001"
    }
}
```

