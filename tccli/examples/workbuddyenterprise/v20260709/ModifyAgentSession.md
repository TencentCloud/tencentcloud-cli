**Example 1: 仅更新会话级配置**

只传 SessionConfig、不传 SessionName，不改会话名称，响应回显当前名称与 SessionConfigProcessed。

Input: 

```
tccli workbuddyenterprise ModifyAgentSession --cli-unfold-argument  \
    --SessionId 736918300000000002 \
    --AgentId 736918300000000001 \
    --SessionConfig.Mcp.Mode APPEND \
    --SessionConfig.Mcp.Items.0.ConnectorId enterprise_key-ad6ece796283 \
    --SessionConfig.Model glm-5
```

Output: 
```
{
    "Response": {
        "SessionId": "736918300000000002",
        "SessionName": "季度报表答疑",
        "SessionConfigProcessed": true,
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

**Example 2: 修改会话名称并更新会话级配置**

同时传 SessionName 与 SessionConfig：先改名，再应用会话级配置（非原子操作，配置失败时改名已生效）。

Input: 

```
tccli workbuddyenterprise ModifyAgentSession --cli-unfold-argument  \
    --SessionId 736918300000000002 \
    --AgentId 736918300000000001 \
    --SessionName 季度报表答疑 \
    --SessionConfig.SystemPrompt.Mode APPEND \
    --SessionConfig.SystemPrompt.Content 回答结尾必须带上标记 SPNEW \
    --SessionConfig.Envs.Mode OVERRIDE \
    --SessionConfig.Envs.Items.0.Key MY_FLAG \
    --SessionConfig.Envs.Items.0.Value on
```

Output: 
```
{
    "Response": {
        "SessionId": "736918300000000002",
        "SessionName": "季度报表答疑",
        "SessionConfigProcessed": true,
        "RequestId": "3c6d138e-1234-5678-9abc-def012345678"
    }
}
```

