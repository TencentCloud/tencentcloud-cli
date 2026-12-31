**Example 1:  修改MAG示例**



Input: 

```
tccli cngw ModifyAIGWMAG --cli-unfold-argument  \
    --GatewayId gateway-9a766f25 \
    --MagId mag-05ea3f4452bb51bc \
    --Name claude-mag-v2 \
    --ModelNames claude-haiku-4-5 \
    --Description 更新后的 Claude 模型访问组
```

Output: 
```
{
    "Response": {
        "RequestId": "3f913edc-7e98-473a-8bf5-cb1d9c06972d"
    }
}
```

