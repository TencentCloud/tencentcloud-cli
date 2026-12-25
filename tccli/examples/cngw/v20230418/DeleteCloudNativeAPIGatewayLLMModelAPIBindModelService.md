**Example 1: 1.0.7 正常请求与成功响应**

展示 1.0.7 支持的请求参数与对应响应结构。调用时请将示例中的网关及资源 ID 替换为实际值。

Input: 

```
tccli cngw DeleteCloudNativeAPIGatewayLLMModelAPIBindModelService --cli-unfold-argument  \
    --GatewayId gateway-04b00666 \
    --ModelAPIId 769ebd672acb4640b0a35a31bd429de9 \
    --ModelServiceId 4bc1ed9534b74838a66b9f788cfd2c00
```

Output: 
```
{
    "Response": {
        "RequestId": "00000000-0000-4000-8000-000000000107",
        "Result": true
    }
}
```

**Example 2: 删除绑定关系**

解除指定模型 API 与模型服务的绑定。

Input: 

```
tccli cngw DeleteCloudNativeAPIGatewayLLMModelAPIBindModelService --cli-unfold-argument  \
    --GatewayId gateway-04b00666 \
    --ModelAPIId 769ebd672acb4640b0a35a31bd429de9 \
    --ModelServiceId 4bc1ed9534b74838a66b9f788cfd2c00
```

Output: 
```
{
    "Response": {
        "RequestId": "e599d785-b852-4ad7-8f94-b51d4d010640",
        "Result": true
    }
}
```

