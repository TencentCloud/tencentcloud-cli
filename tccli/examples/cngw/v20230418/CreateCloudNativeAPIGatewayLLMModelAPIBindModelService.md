**Example 1: 创建模型 API 和模型服务的关联关系**



Input: 

```
tccli cngw CreateCloudNativeAPIGatewayLLMModelAPIBindModelService --cli-unfold-argument  \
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

