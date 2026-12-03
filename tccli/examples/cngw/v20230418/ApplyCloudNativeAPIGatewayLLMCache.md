**Example 1: 应用缓存配置**



Input: 

```
tccli cngw ApplyCloudNativeAPIGatewayLLMCache --cli-unfold-argument  \
    --GatewayId gateway-4eeb0d55 \
    --ResourceType ModelAPI \
    --ResourceId 4896c4fa22b242a4b1ae3839f2698496 \
    --Enable True \
    --ExactCache.Enable True \
    --ExactCache.TTL 3600 \
    --ExactCache.CacheKeyStrategy LastMessage \
    --ExactCache.MaxChainDepth 10 \
    --ExactCache.RedisConfig.Host redis.example.com \
    --ExactCache.RedisConfig.Port 6379 \
    --ExactCache.RedisConfig.Username aigw \
    --ExactCache.RedisConfig.Password ****** \
    --SemanticCache.Enable True \
    --SemanticCache.SimilarityThreshold 0.85 \
    --SemanticCache.MaxTokenDistance 50 \
    --SemanticCache.TTL 600 \
    --SemanticCache.VDBConfig.Host vdb.example.com \
    --SemanticCache.VDBConfig.ApiKey Zc8PCYWzMOoQrIimUTAuQzjOvl3X7bxhy0a1lJo5 \
    --SemanticCache.VDBConfig.Database aigw \
    --SemanticCache.VDBConfig.Account root \
    --EnableCacheIsolation True \
    --CacheIsolationDimension Consumer \
    --CacheOnlySuccess True \
    --CacheHeaderIndicator True
```

Output: 
```
{
    "Response": {
        "Result": {
            "Success": true
        },
        "RequestId": "8ac91e40-fa93-4643-8c71-e27feab8a9d6"
    }
}
```

