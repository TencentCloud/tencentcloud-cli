**Example 1: 获取跨账号日志集列表**



Input: 

```
tccli tione DescribeCrossAccountLogsets --cli-unfold-argument  \
    --Config.PullMode CROSS_ACCOUNT \
    --Config.CrossAccountConfig.Uin 100000000001 \
    --Config.CrossAccountConfig.RoleName cls-cross-account-role \
    --Config.CrossAccountConfig.RoleArn qcs::cam::uin/100000000001:roleName/cls-cross-account-role \
    --Config.CrossAccountConfig.ExternalId llmeval \
    --Config.Region ap-beijing \
    --Filters.0.Key logsetName \
    --Filters.0.Values llmeval-logset \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "Logsets": [
            {
                "LogsetId": "4b324e84-ea47-4dc0-9f96-fa9e41119621",
                "LogsetName": "llmeval-logset",
                "CreateTime": "2026-07-01 14:28:11",
                "TopicCount": 1,
                "Tags": []
            }
        ],
        "RequestId": "requestid"
    }
}
```

