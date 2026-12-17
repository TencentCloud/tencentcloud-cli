**Example 1: 查询已启用的向量模型计费目录**

尚无已验收并启用的目录时返回空列表；启用后包含PriceUnits及PriceItemDefinitions。

Input: 

```
tccli cngw DescribeAIGWLLMModelBillingCatalogs --cli-unfold-argument  \
    --GatewayId gateway-demo0001 \
    --Provider qwen \
    --SceneTypes Embedding \
    --Limit 20 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "RequestId": "11111111-1111-4111-8111-111111111111",
        "Result": {
            "Items": [],
            "TotalCount": 0
        }
    }
}
```

**Example 2: 查询支持按积分计价的视频模型目录**



Input: 

```
tccli cngw DescribeAIGWLLMModelBillingCatalogs --cli-unfold-argument  \
    --GatewayId gateway-demo0001 \
    --Provider vidu \
    --SceneTypes Video \
    --Limit 20 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "RequestId": "11111111-1111-4111-8111-111111111111",
        "Result": {
            "Items": [
                {
                    "CatalogId": "6370f585f0c24310875d77de83aafd53",
                    "CatalogVersion": 2,
                    "Provider": "vidu",
                    "ModelName": "viduq2",
                    "SceneType": "Video",
                    "DisplayName": "viduq2",
                    "PriceUnits": [
                        "PerCredit"
                    ],
                    "SupportedOperations": [
                        "text2video",
                        "reference2video"
                    ],
                    "PriceItemDefinitions": [
                        {
                            "ItemCode": "output_credits",
                            "DisplayName": "任务消耗积分"
                        }
                    ],
                    "MinGatewayVersion": "3.9.9",
                    "Available": true
                }
            ],
            "TotalCount": 1
        }
    }
}
```

