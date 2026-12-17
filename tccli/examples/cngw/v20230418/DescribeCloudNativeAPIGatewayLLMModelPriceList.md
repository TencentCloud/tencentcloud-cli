**Example 1: 按场景查询视频模型单价**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayLLMModelPriceList --cli-unfold-argument  \
    --GatewayId gateway-demo0001 \
    --Filters.0.Name SceneType \
    --Filters.0.Values Video \
    --OnlyApplicableOfficialPrice False \
    --Limit 20 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "RequestId": "11111111-1111-4111-8111-111111111111",
        "Result": {
            "DataList": [
                {
                    "CatalogId": "6370f585f0c24310875d77de83aafd53",
                    "CatalogVersion": 2,
                    "Provider": "vidu",
                    "ModelName": "viduq2",
                    "SceneType": "Video",
                    "PriceType": "Fixed",
                    "PriceUnit": "PerCredit",
                    "Currency": "CNY",
                    "PriceItems": [
                        {
                            "ItemCode": "output_credits",
                            "Price": "0.03125"
                        }
                    ],
                    "ModelPriceId": "22222222222242228222222222222222",
                    "ProviderName": "Vidu",
                    "InputPrice": "",
                    "OutputPrice": "",
                    "CreateTime": "2026-11-04 10:00:00",
                    "UpdateTime": "2026-11-04 10:00:00"
                }
            ],
            "TotalCount": 1,
            "ProviderList": [
                {
                    "Provider": "vidu",
                    "ProviderName": "Vidu"
                }
            ]
        }
    }
}
```

**Example 2: 根据模型供应商过滤**

输入模型供应商的type值进行过滤

Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayLLMModelPriceList --cli-unfold-argument  \
    --GatewayId gateway-******** \
    --Filters.0.Name Provider \
    --Filters.0.Values openai \
    --Limit 10 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "Result": {
            "DataList": [
                {
                    "ModelPriceId": "modelprice-id",
                    "CachedInputPrice": null,
                    "CreateTime": "2026-05-13 10:39:49",
                    "Currency": "CNY",
                    "InputPrice": "0.036000",
                    "ModelName": "gpt-3.5-turbo",
                    "OutputPrice": "0.107000",
                    "PriceType": "Fixed",
                    "PriceUnit": "Per1KTokens",
                    "ProviderName": "OpenAI",
                    "UpdateTime": "2026-05-13 10:39:49"
                }
            ],
            "TotalCount": 4
        },
        "RequestId": "de73cd9c-dd76-4605-b49a-8918ae247cc7"
    }
}
```

