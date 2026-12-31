**Example 1: 修改MCP Tool分组**



Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayMCPToolGroup --cli-unfold-argument  \
    --GatewayId gateway-4a4d0b57 \
    --GroupId 5f488f51-1602-433d-b69d-c8af377db83f \
    --DisplayName 测试分组1 \
    --Description MCP分组1 \
    --ToolCountLimit 20 \
    --ConflictStrategy Reject
```

Output: 
```
{
    "Response": {
        "RequestId": "c7bba279-32b1-49a6-ba7f-2d5989b42267"
    }
}
```

