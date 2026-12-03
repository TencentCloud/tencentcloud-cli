**Example 1: 跨账号检索分析日志**



Input: 

```
tccli tione DescribeCrossAccountLogs --cli-unfold-argument  \
    --Config.PullMode CROSS_ACCOUNT \
    --Config.CrossAccountConfig.Uin 100000000001 \
    --Config.CrossAccountConfig.RoleName cls-cross-account-role \
    --Config.CrossAccountConfig.RoleArn qcs::cam::uin/100000000001:roleName/cls-cross-account-role \
    --Config.CrossAccountConfig.ExternalId llmeval \
    --Config.Region ap-beijing \
    --From 1782896891000 \
    --To 1782983291000 \
    --QueryString model: "glm-5.1" AND input_tokens < 59307 \
    --QuerySyntax 1 \
    --TopicId 38abddba-68a4-4d6f-b2e9-d349bca201be \
    --Sort desc \
    --Limit 20 \
    --Offset 0 \
    --SamplingRate 1 \
    --UseNewAnalysis True \
    --HighLight True
```

Output: 
```
{
    "Response": {
        "Context": "",
        "ListOver": true,
        "Analysis": false,
        "Results": [
            {
                "Time": 1782896891000,
                "TopicId": "38abddba-68a4-4d6f-b2e9-d349bca201be",
                "TopicName": "llmeval-topic",
                "Source": "127.0.0.1",
                "LogJson": "{\"model\":\"glm-5.1\"}"
            }
        ],
        "Columns": [],
        "SamplingRate": 1,
        "RequestId": "requestid"
    }
}
```

