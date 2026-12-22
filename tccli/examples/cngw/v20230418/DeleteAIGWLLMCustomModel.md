**Example 1: 删除 AI 网关自定义模型**

删除指定网关实例下的自定义模型。

Input: 

```
tccli cngw DeleteAIGWLLMCustomModel --cli-unfold-argument  \
    --GatewayId gateway-a1b2c3d4 \
    --CustomModelId cm-7c2e9a10
```

Output: 
```
{
    "Response": {
        "RequestId": "req-8c1a0b35"
    }
}
```

