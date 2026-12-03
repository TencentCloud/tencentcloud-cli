**Example 1: 查询AI缓存配置汇总数据**



Input: 

```
tccli cngw DescribeCloudNativeAPIGatewayLLMCacheOverview --cli-unfold-argument  \
    --GatewayId gateway-4eeb0d55
```

Output: 
```
{
    "Response": {
        "Result": {
            "EnabledCount": 2,
            "ExactCacheCount": 2,
            "SemanticCacheCount": 1,
            "TotalCount": 2
        },
        "RequestId": "f72015ca-9a31-4924-adac-3af1310588b4"
    }
}
```

