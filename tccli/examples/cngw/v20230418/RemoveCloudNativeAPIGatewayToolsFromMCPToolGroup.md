**Example 1: 移除MCP Tool分组内的Tool**



Input: 

```
tccli cngw RemoveCloudNativeAPIGatewayToolsFromMCPToolGroup --cli-unfold-argument  \
    --GatewayId gateway-4a4d0b57 \
    --GroupId f434cee8-a2ba-4ec9-9318-cf30a48b4b06 \
    --ToolIdList 3cd0d223-d110-41ea-b9ae-a40cc4f49052
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "49915621-d205-4e0d-bef9-38b9635ca99f"
    }
}
```

