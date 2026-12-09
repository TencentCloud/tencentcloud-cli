**Example 1: 1.0.7 正常请求与成功响应**

展示 1.0.7 支持的请求参数与对应响应结构。调用时请将示例中的网关及资源 ID 替换为实际值。

Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayLLMModelAPI --cli-unfold-argument  \
    --GatewayId gateway-bb346e76 \
    --ModelAPIId cae62c8faa894a93b48c4dcfe4a8c80e \
    --Name modelapi \
    --BasePath /basepath2 \
    --Description  \
    --ListModelServiceId c6549138344a463a87ae091127471bbe \
    --ModelServiceRoute.SelectedTypes ModelName \
    --ModelServiceRoute.ModelNameConfig.0.ModelServiceId c6549138344a463a87ae091127471bbe \
    --ModelServiceRoute.ModelNameConfig.0.MatchModelName hunyuan-turbos-latest \
    --EnableCrossServiceFallback False \
    --LogConfig.EnableRequestLogPayloads False \
    --LogConfig.EnableResponseLogPayloads False
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "00000000-0000-4000-8000-000000000107"
    }
}
```

**Example 2: 修改模型API**

在指定网关按 ModelAPIId 更新模型 API 的访问路径和路由配置。此示例同时传入模型服务列表和路由策略。

Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayLLMModelAPI --cli-unfold-argument  \
    --GatewayId gateway-bb346e76 \
    --ModelAPIId cae62c8faa894a93b48c4dcfe4a8c80e \
    --Name modelapi \
    --BasePath /basepath2 \
    --Description  \
    --ListModelServiceId c6549138344a463a87ae091127471bbe \
    --ModelServiceRoute.SelectedTypes ModelName \
    --ModelServiceRoute.ModelNameConfig.0.ModelServiceId c6549138344a463a87ae091127471bbe \
    --ModelServiceRoute.ModelNameConfig.0.MatchModelName hunyuan-turbos-latest \
    --EnableCrossServiceFallback False \
    --LogConfig.EnableRequestLogPayloads False \
    --LogConfig.EnableResponseLogPayloads False
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "a8f3bd5a-253a-45c8-b208-e8e13d96f580"
    }
}
```

