**Example 1: 消费者组里移除授权API**



Input: 

```
tccli cngw RemoveCloudNativeAPIGatewayAuthResourceFromConsumerGroup --cli-unfold-argument  \
    --GatewayId gateway-1b59c523 \
    --ConsumerGroupId cg-d4fbcc88676d50 \
    --ResourceType ModelAPI \
    --ResourceIds e3aa4fe271c24bb4aa7cca41db5a4e75
```

Output: 
```
{
    "Response": {
        "RequestId": "35f4eeac-3c95-43ae-9ceb-70f835dd0c1d"
    }
}
```

