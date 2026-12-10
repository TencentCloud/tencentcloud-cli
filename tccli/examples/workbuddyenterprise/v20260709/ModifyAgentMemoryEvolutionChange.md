**Example 1: 给冲突组选边**



Input: 

```
tccli workbuddyenterprise ModifyAgentMemoryEvolutionChange --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025 \
    --EvolutionId ev_01J8QRS \
    --ChangeId ch_002 \
    --ConflictDecisionSet.0.ConflictGroupId cf_001 \
    --ConflictDecisionSet.0.Candidate SIDE_1
```

Output: 
```
{
    "Response": {
        "Change": {
            "ChangeId": "ch_002",
            "Operation": "UPDATE",
            "Domain": "customer-response",
            "Topic": "complaint-handling",
            "Title": "投诉首次响应时限",
            "Body": "客户投诉 24 小时内首次响应。",
            "Rationale": "团队统一服务口径",
            "SupportCount": 5,
            "Rejected": false,
            "RejectReason": "",
            "SourceSet": [],
            "ConflictGroupSet": [
                {
                    "ConflictGroupId": "cf_001",
                    "Point": "首次响应时限是 24 小时还是 48 小时",
                    "SideSet": [
                        {
                            "Candidate": "SIDE_1",
                            "Statement": "24 小时内首次响应",
                            "SupportCount": 5
                        },
                        {
                            "Candidate": "SIDE_2",
                            "Statement": "48 小时内首次响应",
                            "SupportCount": 2
                        }
                    ],
                    "DefaultCandidate": "SIDE_1",
                    "ChosenCandidate": "SIDE_1",
                    "Confirmed": true
                }
            ]
        },
        "UnconfirmedConflictGroupCount": 0,
        "RejectedChangeCount": 0,
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

**Example 2: 修改正文并驳回本条**



Input: 

```
tccli workbuddyenterprise ModifyAgentMemoryEvolutionChange --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025 \
    --EvolutionId ev_01J8QRS \
    --ChangeId ch_004 \
    --Title 周报采用结论先行结构 \
    --Rejected True \
    --RejectReason 仅个人偏好，不适合写入共享记忆
```

Output: 
```
{
    "Response": {
        "Change": {
            "ChangeId": "ch_004",
            "Operation": "ADD",
            "Domain": "weekly-report",
            "Topic": "structure",
            "Title": "周报采用结论先行结构",
            "Body": "周报先写结论与风险。",
            "Rationale": "",
            "SupportCount": 1,
            "Rejected": true,
            "RejectReason": "仅个人偏好，不适合写入共享记忆",
            "SourceSet": [],
            "ConflictGroupSet": []
        },
        "UnconfirmedConflictGroupCount": 0,
        "RejectedChangeCount": 1,
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

