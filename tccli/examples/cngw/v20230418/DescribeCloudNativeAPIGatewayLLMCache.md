**Example 1: 查询AI缓存**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayLLMCache --cli-unfold-argument  \
    --GatewayId gateway-4eeb0d55 \
    --ResourceType ModelAPI \
    --ResourceId 4896c4fa22b242a4b1ae3839f2698496
```

Output: 
```
{
    "Response": {
        "Result": {
            "CacheHeaderIndicator": true,
            "CacheIsolationDimension": "Consumer",
            "CacheOnlySuccess": true,
            "Enable": true,
            "EnableCacheIsolation": true,
            "ExactCache": {
                "CacheKeyStrategy": "LastMessage",
                "Enable": true,
                "MaxChainDepth": 10,
                "RedisConfig": {
                    "Host": "redis.example.com",
                    "Password": "******",
                    "Port": 6379,
                    "Username": "aigw"
                },
                "TTL": 3600
            },
            "GatewayId": "gateway-4eeb0d55",
            "ResourceId": "4896c4fa22b242a4b1ae3839f2698496",
            "ResourceType": "ModelAPI",
            "SemanticCache": {
                "Enable": true,
                "MaxTokenDistance": 50,
                "SimilarityThreshold": 0.85,
                "TTL": 600,
                "VDBConfig": {
                    "Account": "root",
                    "ApiKey": "******",
                    "Database": "aigw",
                    "Host": "vdb.example.com"
                }
            }
        },
        "RequestId": "163e43e5-caa7-4f22-8270-345a4b2ec1a6"
    }
}
```

