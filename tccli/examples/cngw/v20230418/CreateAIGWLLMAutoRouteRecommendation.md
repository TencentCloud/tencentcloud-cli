**Example 1: 创建 AUTO 路由推荐**

提交推荐任务并返回任务 ID。

Input: 

```
tccli cngw CreateAIGWLLMAutoRouteRecommendation --cli-unfold-argument  \
    --GatewayId gateway-a1b2c3d4 \
    --ModelServiceIds svc-coder svc-fast
```

Output: 
```
{
    "Response": {
        "RequestId": "req-8c1a0b39",
        "Result": {
            "Success": true,
            "ID": "task-8c1a0b39"
        }
    }
}
```

