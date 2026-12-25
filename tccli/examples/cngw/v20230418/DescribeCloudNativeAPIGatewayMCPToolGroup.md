**Example 1: 查询MCP Tool分组的详情**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayMCPToolGroup --cli-unfold-argument  \
    --GatewayId gateway-4a4d0b57 \
    --GroupId f434cee8-a2ba-4ec9-9318-cf30a48b4b06
```

Output: 
```
{
    "Response": {
        "Result": {
            "ConflictStrategy": "AutoPrefix",
            "CreateTime": "2026-05-25 15:50:00",
            "Description": "MCP分组",
            "DisplayName": "测试分组3",
            "GroupId": "f434cee8-a2ba-4ec9-9318-cf30a48b4b06",
            "MCPEndpoint": "/mcpservers/test-toolgroup-3/mcp",
            "Name": "test-toolgroup-3",
            "Status": "Online",
            "ToolCountLimit": 10,
            "UpdateTime": "2026-05-25 15:50:00"
        },
        "RequestId": "02b0f4cf-c267-45b1-a871-8913d4ded63a"
    }
}
```

