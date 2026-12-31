**Example 1: 修改云原生API网关实例基础信息**

修改云原生API网关实例基础信息

Input: 

```
tccli cngw ModifyCloudNativeAPIGateway --cli-unfold-argument  \
    --GatewayId gateway-xxx \
    --Name kong-gateway \
    --Description Kong 网关描述
```

Output: 
```
{
    "Response": {
        "RequestId": "9922cab4-4ad3-4146-9535-cbc788082899"
    }
}
```

