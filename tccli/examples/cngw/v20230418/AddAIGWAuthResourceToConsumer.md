**Example 1: 为消费者批量添加资源授权**



Input: 

```
tccli cngw AddAIGWAuthResourceToConsumer --cli-unfold-argument  \
    --GatewayId gateway-******** \
    --ConsumerId 048e0c69-ffb2-4ec7-aaaa-97c1e11f**** \
    --ResourceType ModelAPI \
    --ResourceIds 404dd8b5cb70496781e06b88f073****
```

Output: 
```
{
    "Response": {
        "RequestId": "19e8ad8b-7460-43fe-b6a6-8d940f1b8374"
    }
}
```

