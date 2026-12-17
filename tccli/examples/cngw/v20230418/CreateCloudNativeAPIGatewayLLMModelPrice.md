**Example 1: 创建按积分计价的视频模型单价**



Input: 

```
tccli cngw CreateCloudNativeAPIGatewayLLMModelPrice --cli-unfold-argument  \
    --GatewayId gateway-demo0001 \
    --CatalogId 6370f585f0c24310875d77de83aafd53 \
    --CatalogVersion 2 \
    --Provider vidu \
    --ModelName viduq2 \
    --SceneType Video \
    --PriceType Fixed \
    --PriceUnit PerCredit \
    --Currency CNY \
    --PriceItems.0.ItemCode output_credits \
    --PriceItems.0.Price 0.03125
```

Output: 
```
{
    "Response": {
        "RequestId": "11111111-1111-4111-8111-111111111111",
        "Result": {
            "Success": true,
            "ModelPriceId": "22222222222242228222222222222222"
        }
    }
}
```

**Example 2: 创建模型单价配置成功**



Input: 

```
tccli cngw CreateCloudNativeAPIGatewayLLMModelPrice --cli-unfold-argument  \
    --GatewayId gateway-f634c3b0 \
    --Provider custom \
    --ModelName test-model \
    --PriceType Tiered \
    --PriceUnit Per1MTokens \
    --Currency CNY \
    --CustomProviderName my_custom_service \
    --Tiers.0.TierIndex 1 \
    --Tiers.0.MinPromptTokens 0 \
    --Tiers.0.InputPrice 1.0 \
    --Tiers.0.OutputPrice 2.0 \
    --Tiers.0.MaxPromptTokens 100 \
    --Tiers.0.CachedInputPrice 0.5
```

Output: 
```
{
    "Response": {
        "Result": {
            "ModelPriceId": "29e9f2bcd5084f83b034f296c631a987",
            "Success": true
        },
        "RequestId": "7c413090-94ba-409d-a046-93825a66cd4a"
    }
}
```

