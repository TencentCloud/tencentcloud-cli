**Example 1: 获取跨账号日志主题列表**



Input: 

```
tccli tione DescribeCrossAccountTopics --cli-unfold-argument  \
    --Config.PullMode CROSS_ACCOUNT \
    --Config.CrossAccountConfig.Uin 100000000001 \
    --Config.CrossAccountConfig.RoleName cls-cross-account-role \
    --Config.CrossAccountConfig.RoleArn qcs::cam::uin/100000000001:roleName/cls-cross-account-role \
    --Config.CrossAccountConfig.ExternalId llmeval \
    --Config.Region ap-beijing \
    --Filters.0.Key topicName \
    --Filters.0.Values llmeval-topic \
    --Offset 0 \
    --Limit 20 \
    --PreciseSearch 1 \
    --BizType 0
```

Output: 
```
{
    "Response": {
        "Topics": [
            {
                "LogsetId": "4b324e84-ea47-4dc0-9f96-fa9e41119621",
                "TopicId": "38abddba-68a4-4d6f-b2e9-d349bca201be",
                "TopicName": "llmeval-topic",
                "PartitionCount": 1,
                "Index": true,
                "CreateTime": "2026-07-01 14:28:11",
                "Status": true,
                "Tags": []
            }
        ],
        "TotalCount": 1,
        "RequestId": "requestid"
    }
}
```

