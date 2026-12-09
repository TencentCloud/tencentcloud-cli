**Example 1: 修改**

为指定模型 API 配置 IP 黑白名单。通过 RestrictionType 选择名单类型，并在 AddressList 中填写地址。

Input: 

```
tccli cngw ModifyAIGWLLMModelAPIIPRestriction --cli-unfold-argument  \
    --GatewayId gateway-bb346e76 \
    --ModelAPIId 7e01bc3d338148728ab02e9b854b911e \
    --Enable True \
    --RestrictionType whiteList \
    --AddressList 1**.*.*.*/24
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "d347cd02-0b53-49e9-ac98-6137f5c8dbb2"
    }
}
```

