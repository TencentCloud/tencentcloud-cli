**Example 1: 查询进化详情**



Input: 

```
tccli workbuddyenterprise DescribeAgentMemoryEvolution --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025 \
    --EvolutionId ev_01J8QRS \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "EvolutionId": "ev_01J8QRS",
        "VersionName": "prod-3",
        "Status": "PENDING_REVIEW",
        "ReviewStatus": "PENDING",
        "CreatedTime": "2026-11-18T01:12:00Z",
        "ExpiredTime": "2026-11-21T01:12:00Z",
        "UnconfirmedConflictGroupCount": 1,
        "RejectedChangeCount": 0,
        "TotalCount": 1,
        "ChangeSet": [
            {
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
                "SourceSet": [
                    {
                        "Domain": "customer-service",
                        "Topic": "complaint"
                    }
                ],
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
                        "ChosenCandidate": "",
                        "Confirmed": false
                    }
                ]
            }
        ],
        "ReviewHistorySet": [
            {
                "ReviewId": "rv_01J8TUV",
                "Decision": "APPROVE",
                "Reason": "",
                "Reviewer": {
                    "UserId": "100012345678",
                    "UserIdType": "TENCENTCLOUD"
                },
                "Result": "FAILED",
                "CreatedTime": "2026-11-17T08:10:00Z"
            }
        ],
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

