**Example 1: 查询记忆概览**

创建人调用：两级记忆都可见

Input: 

```
tccli workbuddyenterprise DescribeAgentMemorySummary --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025
```

Output: 
```
{
    "Response": {
        "AgentId": "736918300000000001",
        "VersionId": "2118000768319873025",
        "MemoryEnabled": true,
        "AgentMemory": {
            "Visible": true,
            "Summary": "团队约定：交付物默认使用英文。",
            "GeneratedTime": "2026-11-18T01:40:00Z",
            "LatestEdit": {
                "Status": "SUCCEEDED",
                "EntriesWritten": 3,
                "InstructionDigest": "交付物默认使用英文",
                "Operator": {
                    "UserId": "100012345678",
                    "UserIdType": "TENCENTCLOUD"
                },
                "CreatedTime": "2026-11-18T05:32:00Z",
                "FinishedTime": "2026-11-18T05:33:10Z"
            }
        },
        "UserMemory": {
            "Visible": true,
            "Summary": "你偏好简洁的回答。",
            "GeneratedTime": "2026-11-19T02:00:00Z",
            "LatestImport": {
                "ImportId": "im_01J8QRS",
                "Status": "SUCCEEDED",
                "SegmentCount": 2,
                "SubmittedCount": 2,
                "SucceededCount": 2,
                "FailedCount": 0,
                "Operator": {
                    "UserId": "100012345678",
                    "UserIdType": "TENCENTCLOUD"
                },
                "CreatedTime": "2026-11-19T01:58:00Z",
                "FinishedTime": "2026-11-19T02:00:00Z"
            }
        },
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

**Example 2: 无 Agent 级权限的成员**

Agent 级只返回 Visible=false；个人级概览读取失败时 SummaryUnavailable=true，不能当作尚无概览

Input: 

```
tccli workbuddyenterprise DescribeAgentMemorySummary --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025
```

Output: 
```
{
    "Response": {
        "AgentId": "736918300000000001",
        "VersionId": "2118000768319873025",
        "MemoryEnabled": true,
        "AgentMemory": {
            "Visible": false,
            "Summary": ""
        },
        "UserMemory": {
            "Visible": true,
            "Summary": "",
            "SummaryUnavailable": true
        },
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

