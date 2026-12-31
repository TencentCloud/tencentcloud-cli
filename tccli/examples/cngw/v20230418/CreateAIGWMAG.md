**Example 1: 创建MAG示例**



Input: 

```
tccli cngw CreateAIGWMAG --cli-unfold-argument  \
    --GatewayId gateway-9a766f25 \
    --Name claude-mag \
    --ModelNames claude-haiku-4-5 \
    --Description Claude 模型访问组
```

Output: 
```
{
    "Response": {
        "Result": {
            "ID": "mag-05ea3f4452bb51bc",
            "Success": true
        },
        "RequestId": "9dd1d841-1512-44a5-8221-b83d0930105f"
    }
}
```

