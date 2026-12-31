**Example 1: 查询MCP Tool分组内的Tool列表**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayMCPToolGroupToolList --cli-unfold-argument  \
    --GatewayId gateway-4a4d0b57 \
    --GroupId f434cee8-a2ba-4ec9-9318-cf30a48b4b06 \
    --Keyword test_tool_1 \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "Result": {
            "DataList": [
                {
                    "AliasName": "test_tool_1",
                    "CreateTime": "2026-05-25 08:55:09",
                    "ServerId": "2590eefc-2755-4e30-84e0-5c8c4f5a3048",
                    "ServerName": "mcp_test_hostip_1",
                    "Status": "Enable",
                    "ToolId": "3cd0d223-d110-41ea-b9ae-a40cc4f49052",
                    "ToolName": "test_tool_1"
                }
            ],
            "TotalCount": 1
        },
        "RequestId": "6e17869a-3d0d-4719-a597-771364b2aeed"
    }
}
```

