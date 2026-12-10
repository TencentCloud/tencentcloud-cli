**Example 1: 修改 Agent 级记忆**



Input: 

```
tccli workbuddyenterprise CreateAgentMemoryEdit --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2118000768319873025 \
    --Scope AGENT \
    --Instruction 交付物默认使用英文 \
    --ClientToken 4c1f9a7e-2b3d-4e5f-8a9b-0c1d2e3f4a5b
```

Output: 
```
{
    "Response": {
        "Scope": "AGENT",
        "Status": "QUEUED",
        "CreatedTime": "2026-11-18T05:32:00Z",
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

