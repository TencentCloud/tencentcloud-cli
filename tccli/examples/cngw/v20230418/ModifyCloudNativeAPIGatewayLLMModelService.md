**Example 1: 修改模型服务**



Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayLLMModelService --cli-unfold-argument  \
    --GatewayId gateway-01f976d0 \
    --ModelServiceId 843a043a19d445a8a27e5be0fd182a0c \
    --Name qwen \
    --ModelSelector PassThrough \
    --EnableModelParamCheck False \
    --Description  \
    --UpstreamURL https://dashscope.aliyuncs.com
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "ec1c252b-1306-42d5-9ad1-368f76aade3f"
    }
}
```

**Example 2: 修改模型服务的上游压缩协商**

将指定模型服务的 DisableUpstreamCompression 设为 false，恢复原有上游请求头。不传该字段则保持原值。

Input: 

```
tccli cngw ModifyCloudNativeAPIGatewayLLMModelService --cli-unfold-argument  \
    --GatewayId gateway-aeb0be15 \
    --ModelServiceId model-service-123
```

Output: 
```
{
    "Response": {
        "Result": true,
        "RequestId": "req-124"
    }
}
```

