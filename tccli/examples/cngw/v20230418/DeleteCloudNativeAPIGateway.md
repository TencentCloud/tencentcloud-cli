**Example 1: 删除云原生API网关实例**



Input: 

```
tccli cngw DeleteCloudNativeAPIGateway --cli-unfold-argument  \
    --GatewayId gateway-xxx
```

Output: 
```
{
    "Response": {
        "RequestId": "9922cab4-4ad3-4146-9535-cbc788082899",
        "Result": {
            "GatewayId": "gateway-8d8b6b2d",
            "Status": "Deleting"
        }
    }
}
```

