**Example 1: 调用示例**



Input: 

```
tccli csip DescribeAIAgentOverview --cli-unfold-argument  \
    --MemberId mem-tencent-90*************0
```

Output: 
```
{
    "Response": {
        "AIAgentStat": [
            {
                "Name": "********",
                "Count": 12
            },
            {
                "Name": "**********",
                "Count": 3
            }
        ],
        "SandboxStat": [
            {
                "Name": "ACL",
                "RuleEnabledCount": 2,
                "RuleCount": 3,
                "AssetEnabledCount": 8,
                "AssetCount": 12,
                "AlertCount": 5,
                "AlertNewCount": 1
            },
            {
                "Name": "DLP",
                "RuleEnabledCount": 1,
                "RuleCount": 1,
                "AssetEnabledCount": 4,
                "AssetCount": 12,
                "AlertCount": 2,
                "AlertNewCount": 0
            },
            {
                "Name": "LLM_AUDIT",
                "RuleEnabledCount": 0,
                "RuleCount": 0,
                "AssetEnabledCount": 0,
                "AssetCount": 12,
                "AlertCount": 0,
                "AlertNewCount": 0
            }
        ],
        "SkillScanStat": {
            "AlertCount": 2,
            "AlertNewCount": 1,
            "AssetCount": 12
        },
        "CredStat": {
            "LocalCount": 6,
            "EscrowCount": 2
        },
        "RequestId": "9d9a9182-3c03-4e36-9fcf-3021a3af27ba"
    }
}
```

