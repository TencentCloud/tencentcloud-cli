**Example 1: 修改视频模型的积分单价**



Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayLLMModelPrice --cli-unfold-argument  \
    --GatewayId gateway-demo0001 \
    --ModelPriceId 22222222222242228222222222222222 \
    --PriceItems.0.ItemCode output_credits \
    --PriceItems.0.Price 0.035
```

Output: 
```
{
    "Response": {
        "RequestId": "11111111-1111-4111-8111-111111111111"
    }
}
```

**Example 2: 编辑模型单价成功**



Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayLLMModelPrice --cli-unfold-argument  \
    --GatewayId gateway-9cbe2ff0 \
    --ModelPriceId 36df308a83e942599faa61c3a9a40f81 \
    --InputPrice 1 \
    --OutputPrice 2 \
    --PriceType Fixed \
    --PriceUnit Per1MTokens \
    --Currency CNY \
    --Provider custom
```

Output: 
```
{
    "Response": {
        "RequestId": "2859e53e-1f19-46d4-92aa-b1d877edc853"
    }
}
```

