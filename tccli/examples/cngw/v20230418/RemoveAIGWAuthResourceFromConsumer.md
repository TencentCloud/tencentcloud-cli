**Example 1: 移除消费者的资源授权**



Input: 

```
tccli cngw RemoveAIGWAuthResourceFromConsumer --cli-unfold-argument  \
    --GatewayId gateway-******** \
    --ConsumerId 048e0c69-ffb2-4ec7-aaaa-97c1e11f**** \
    --ResourceType ModelAPI \
    --ResourceIds 404dd8b5cb70496781e06b88f073****
```

Output: 
```
{
    "Response": {
        "RequestId": "12f77815-d0ef-48b5-bcf6-0ae891471660"
    }
}
```

