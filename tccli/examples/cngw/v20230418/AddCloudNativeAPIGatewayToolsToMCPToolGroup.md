**Example 1: 向MCP Tool分组中添加Tools**



Input: 

```
tccli cngw AddCloudNativeAPIGatewayToolsToMCPToolGroup --cli-unfold-argument  \
    --GatewayId gateway-4a4d0b57 \
    --GroupId f434cee8-a2ba-4ec9-9318-cf30a48b4b06 \
    --ToolIdList 3cd0d223-d110-41ea-b9ae-a40cc4f49052
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "23b7d820-1f70-423f-8aac-b9f340e1f5cc"
    }
}
```

