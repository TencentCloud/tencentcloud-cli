**Example 1: 1.0.7 正常请求与成功响应**

展示 1.0.7 支持的请求参数与对应响应结构。调用时请将示例中的网关及资源 ID 替换为实际值。

Input: 

```
tccli cngw CreateCloudNativeAPIGatewayLLMModelAPI --cli-unfold-argument  \
    --GatewayId gateway-bb346e76 \
    --Name modelapi \
    --SceneType Chat \
    --RequestProtocol openai \
    --ListModelServiceId c6549138344a463a87ae091127471bbe \
    --RouteList.0.Name base \
    --RouteList.0.Methods POST \
    --RouteList.0.Paths /v1/chat/completions \
    --BasePath /basepath \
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
        "ModelAPIId": "cae62c8faa894a93b48c4dcfe4a8c80e",
        "Result": true,
        "RequestId": "00000000-0000-4000-8000-000000000107"
    }
}
```

**Example 2: 创建模型API**

在指定网关创建模型 API，填写模型服务、请求协议、访问路径和路由策略。

Input: 

```
tccli cngw CreateCloudNativeAPIGatewayLLMModelAPI --cli-unfold-argument  \
    --GatewayId gateway-bb346e76 \
    --Name modelapi \
    --SceneType Chat \
    --RequestProtocol openai \
    --ListModelServiceId c6549138344a463a87ae091127471bbe \
    --RouteList.0.Name base \
    --RouteList.0.Methods POST \
    --RouteList.0.Paths /v1/chat/completions \
    --BasePath /basepath \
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
        "ModelAPIId": "cae62c8faa894a93b48c4dcfe4a8c80e",
        "Result": true,
        "RequestId": "19c52064-af4e-477e-8353-9fc2cc6a0df7"
    }
}
```

