**Example 1: 查询待审的进化记录**



Input: 

```
tccli workbuddyenterprise DescribeAgentMemoryEvolutionList --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025 \
    --Status PENDING_REVIEW \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "EvolutionSet": [
            {
                "EvolutionId": "ev_01J8QRS",
                "Status": "PENDING_REVIEW",
                "ReviewStatus": "PENDING",
                "ChangeCount": 12,
                "RejectedChangeCount": 1,
                "UnconfirmedConflictGroupCount": 2,
                "CreatedTime": "2026-11-18T01:12:00Z",
                "ExpiredTime": "2026-11-21T01:12:00Z"
            }
        ],
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

