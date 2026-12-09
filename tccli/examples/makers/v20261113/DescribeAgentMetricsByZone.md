**Example 1: 查询站点级 Agent 可观测指标概览**



Input: 

```
tccli makers DescribeAgentMetricsByZone --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --StartTime 1796713200 \
    --EndTime 1796799600 \
    --TimeRange 24hour \
    --Environment all \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "Charts": [
            {
                "Key": "agent_call_chart",
                "Series": [],
                "Title": "Agent 调用",
                "Unit": "次"
            }
        ],
        "HitLimit": false,
        "Overview": [
            {
                "Key": "agent_call",
                "Label": "Agent 调用",
                "Value": 0
            }
        ],
        "Projects": [
            {
                "AgentCall": 0,
                "ModelCall": 0,
                "ProjectId": "makers-******poau5c",
                "ProjectName": "consume-agents"
            }
        ],
        "Total": 1,
        "RequestId": "87986d80-ae8d-4ae8-9ae5-235f0403f3b0"
    }
}
```

