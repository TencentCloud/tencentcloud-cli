**Example 1: 导入个人记忆**



Input: 

```
tccli workbuddyenterprise CreateAgentMemoryImport --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025 \
    --Scope USER \
    --Content # 个人偏好
回答尽量简洁。
```

Output: 
```
{
    "Response": {
        "ImportId": "im_01J8QRS",
        "Scope": "USER",
        "Status": "RUNNING",
        "SegmentCount": 1,
        "SubmittedCount": 1,
        "CreatedTime": "2026-11-19T01:58:00Z",
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

