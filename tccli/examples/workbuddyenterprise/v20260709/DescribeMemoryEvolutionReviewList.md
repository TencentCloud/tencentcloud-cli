**Example 1: 查询待审与提交中的进化记录**

ExpiringSoonCount 是待审中 48 小时内到期的数量

Input: 

```
tccli workbuddyenterprise DescribeMemoryEvolutionReviewList --cli-unfold-argument  \
    --Filters.0.Name Status \
    --Filters.0.Values PENDING_REVIEW SUBMITTING \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "ExpiringSoonCount": 1,
        "ReviewSet": [
            {
                "EvolutionId": "ev_01J8QRS",
                "Status": "PENDING_REVIEW",
                "ReviewStatus": "PENDING",
                "ChangeCount": 12,
                "RejectedChangeCount": 0,
                "UnconfirmedConflictGroupCount": 2,
                "CreatedTime": "2026-11-18T01:12:00Z",
                "ExpiredTime": "2026-11-21T01:12:00Z",
                "AgentId": "736918300000000001",
                "AgentName": "客服助手",
                "VersionId": "2118000768319873025",
                "VersionName": "prod-3"
            }
        ],
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

**Example 2: 角标取数**

只读 TotalCount 作为角标，Limit 传 1

Input: 

```
tccli workbuddyenterprise DescribeMemoryEvolutionReviewList --cli-unfold-argument  \
    --Filters.0.Name Status \
    --Filters.0.Values PENDING_REVIEW \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "TotalCount": 3,
        "ExpiringSoonCount": 1,
        "ReviewSet": [
            {
                "EvolutionId": "ev_01J8QRS",
                "Status": "PENDING_REVIEW",
                "ReviewStatus": "PENDING",
                "ChangeCount": 12,
                "RejectedChangeCount": 0,
                "UnconfirmedConflictGroupCount": 2,
                "CreatedTime": "2026-11-18T01:12:00Z",
                "ExpiredTime": "2026-11-21T01:12:00Z",
                "AgentId": "736918300000000001",
                "AgentName": "客服助手",
                "VersionId": "2118000768319873025",
                "VersionName": "prod-3"
            }
        ],
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

