**Example 1: 查询消费者组关联配额列表**



Input: 

```
tccli cngw DescribeAIGWConsumerGroupAIQuotaList --cli-unfold-argument  \
    --GatewayId gateway-example \
    --ConsumerGroupId 00000000-0000-4000-8000-000000000012 \
    --RelationType CurrentAndAncestors \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "Result": {
            "TotalCount": 0,
            "DataList": [],
            "AlarmStatistics": {
                "ExceededCount": 0,
                "NearLimitCount": 0,
                "WarningCount": 0,
                "TotalAlarmCount": 0
            },
            "OrganizationRevision": "revision-example"
        },
        "RequestId": "00000000-0000-0000-0000-000000000001"
    }
}
```

