**Example 1: 查询**

查询已配置黑白名单的模型 API，返回当前启用状态、名单类型和地址列表。

Input: 

```
tccli cngw DescribeAIGWLLMModelAPIIPRestriction --cli-unfold-argument  \
    --GatewayId gateway-bb346e76 \
    --ModelAPIId 7e01bc3d338148728ab02e9b854b911e
```

Output: 
```
{
    "Response": {
        "Result": {
            "AddressList": [
                "1**.*.*.*/24"
            ],
            "Enable": true,
            "RestrictionType": "whiteList"
        },
        "RequestId": "5effbd06-bff2-42af-8776-9e4c51bba866"
    }
}
```

**Example 2: 查询未配置黑白名单的模型 API**

在支持空名单回包的管控版本中，未配置 IP 黑白名单或网关不支持该能力时，返回 Enable=false、AddressList=[]，并省略 RestrictionType。

Input: 

```
tccli cngw DescribeAIGWLLMModelAPIIPRestriction --cli-unfold-argument  \
    --GatewayId gateway-bb346e76 \
    --ModelAPIId 7e01bc3d338148728ab02e9b854b911e
```

Output: 
```
{
    "Response": {
        "Result": {
            "Enable": false,
            "AddressList": []
        },
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

