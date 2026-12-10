**Example 1: 批准本轮进化**



Input: 

```
tccli workbuddyenterprise CreateAgentMemoryEvolutionReview --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025 \
    --EvolutionId ev_01J8QRS \
    --Decision APPROVE \
    --Reason 符合团队交付规范 \
    --ClientToken 4c1f9a7e-2b3d-4e5f-8a9b-0c1d2e3f4a5b
```

Output: 
```
{
    "Response": {
        "EvolutionId": "ev_01J8QRS",
        "ReviewId": "rv_01J8TUV",
        "Status": "SUBMITTING",
        "AcceptedChangeCount": 10,
        "RejectedChangeCount": 2,
        "Reviewer": {
            "UserId": "100012345678",
            "UserIdType": "TENCENTCLOUD"
        },
        "CreatedTime": "2026-11-18T07:10:00Z",
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

