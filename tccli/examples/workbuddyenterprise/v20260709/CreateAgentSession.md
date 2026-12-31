**Example 1: 创建 Agent 会话**



Input: 

```
tccli workbuddyenterprise CreateAgentSession --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2087791755109965825
```

Output: 
```
{
    "Response": {
        "SessionId": "sess-9f3c1a2b7d4e",
        "EndpointSet": [
            {
                "EndpointType": "PUBLIC",
                "Url": "https://736918300000000001-tc-nanjing.example-workbuddy.com"
            }
        ],
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

**Example 2: 创建 Agent 会话并设置会话级临时配置**

创建会话时通过 SessionConfig 叠加 Skill、专家、MCP、系统提示词、模型与环境变量，仅作用于当前会话。

Input: 

```
tccli workbuddyenterprise CreateAgentSession --cli-unfold-argument  \
    --AgentId 736918300000000001 \
    --VersionId 2087791755109965825 \
    --SessionConfig.Skills.Mode APPEND \
    --SessionConfig.Skills.Items.0.Type BUILTIN \
    --SessionConfig.Skills.Items.0.Id skill_xxx \
    --SessionConfig.Skills.Items.0.Version 1.0.0 \
    --SessionConfig.Experts.Mode APPEND \
    --SessionConfig.Experts.Items.0.Id expert_xxx \
    --SessionConfig.Experts.Items.0.Source MARKET \
    --SessionConfig.Mcp.Mode APPEND \
    --SessionConfig.Mcp.Items.0.ConnectorId enterprise_key-ad6ece796283 \
    --SessionConfig.SystemPrompt.Mode APPEND \
    --SessionConfig.SystemPrompt.Content 回答尽量简短。 \
    --SessionConfig.Model glm-5 \
    --SessionConfig.Envs.Mode APPEND \
    --SessionConfig.Envs.Items.0.Key MY_FLAG \
    --SessionConfig.Envs.Items.0.Value on
```

Output: 
```
{
    "Response": {
        "SessionId": "sess-9f3c1a2b7d4e",
        "EndpointSet": [
            {
                "EndpointType": "PUBLIC",
                "Url": "https://736918300000000001-tc-nanjing.example-workbuddy.com"
            }
        ],
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

