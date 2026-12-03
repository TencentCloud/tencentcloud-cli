**Example 1: 获取跨账号日志数量直方图**



Input: 

```
tccli tione DescribeCrossAccountLogHistogram --cli-unfold-argument  \
    --Config.PullMode CROSS_ACCOUNT \
    --Config.CrossAccountConfig.Uin 100000000001 \
    --Config.CrossAccountConfig.RoleName cls-cross-account-role \
    --Config.CrossAccountConfig.RoleArn qcs::cam::uin/100000000001:roleName/cls-cross-account-role \
    --Config.CrossAccountConfig.ExternalId llmeval \
    --Config.Region ap-beijing \
    --From 1782896891000 \
    --To 1782983291000 \
    --Query model: "glm-5.1" AND input_tokens < 59307 \
    --TopicId 38abddba-68a4-4d6f-b2e9-d349bca201be \
    --Interval 60000 \
    --SyntaxRule 1
```

Output: 
```
{
    "Response": {
        "Interval": 60000,
        "TotalCount": 18,
        "HistogramInfos": [
            {
                "Count": 18,
                "BTime": 1782896880000
            }
        ],
        "RequestId": "requestid"
    }
}
```

