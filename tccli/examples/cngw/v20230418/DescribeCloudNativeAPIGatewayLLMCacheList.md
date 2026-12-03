**Example 1: 查询缓存配置列表**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayLLMCacheList --cli-unfold-argument  \
    --GatewayId gateway-4eeb0d55 \
    --Offset 0 \
    --Limit 10
```

Output: 
```
{
    "Response": {
        "Result": {
            "DataList": [
                {
                    "CacheHeaderIndicator": true,
                    "CacheIsolationDimension": "Consumer",
                    "CacheOnlySuccess": true,
                    "CacheTypes": [
                        "ExactCache"
                    ],
                    "CreateTime": "2026-04-22 17:02:54",
                    "Enable": true,
                    "EnableCacheIsolation": true,
                    "ExactCache": {
                        "CacheKeyStrategy": "last_message",
                        "Enable": true,
                        "MaxChainDepth": 10,
                        "RedisConfig": {
                            "Host": "10.0.2.193",
                            "Port": 6379,
                            "Username": "aigw"
                        },
                        "TTL": 3600
                    },
                    "GatewayId": "gateway-4eeb0d55",
                    "ModifyTime": "2026-04-22 17:02:55",
                    "ResourceId": "a084d3874a434ecba110250d2bf69d64",
                    "ResourceName": "ds-chat",
                    "ResourceType": "ModelAPI",
                    "SemanticCache": {
                        "Enable": false,
                        "MaxTokenDistance": 0,
                        "SimilarityThreshold": 0,
                        "TTL": 0,
                        "VDBConfig": null
                    }
                }
            ],
            "TotalCount": 2
        },
        "RequestId": "628d000f-99c3-4adb-86b6-0af7297cb19b"
    }
}
```

