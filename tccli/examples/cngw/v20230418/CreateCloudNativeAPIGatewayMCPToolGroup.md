**Example 1: 创建MCP Tool分组**



Input: 

```
tccli cngw CreateCloudNativeAPIGatewayMCPToolGroup --cli-unfold-argument  \
    --GatewayId gateway-4a4d0b57 \
    --Name test-toolgroup-3 \
    --DisplayName 测试分组3 \
    --Description MCP分组 \
    --ToolCountLimit 10 \
    --ConflictStrategy AutoPrefix
```

Output: 
```
{
    "Response": {
        "Result": {
            "ID": "f434cee8-a2ba-4ec9-9318-cf30a48b4b06",
            "Success": true
        },
        "RequestId": "aac1c933-5b95-45f0-9e4c-14d093cd6f5b"
    }
}
```

