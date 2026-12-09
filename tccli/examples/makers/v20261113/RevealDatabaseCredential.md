**Example 1: 查询 Data API 凭据**

仅展示凭据形状，不包含可用密钥或数据库密码。

Input: 

```
tccli makers RevealDatabaseCredential --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --DatabaseId makers-kb*****xk \
    --Scope authenticator
```

Output: 
```
{
    "Response": {
        "DatabaseId": "makers-kb*****xk",
        "Scope": "authenticator",
        "PublishableKey": "pk_*****",
        "SecretKey": "sk_*****",
        "DataApiHost": "*****.example.invalid",
        "DataApiUrl": "https://*****.example.invalid/rest/v1",
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

