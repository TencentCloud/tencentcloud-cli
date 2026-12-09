**Example 1: 只轮换 SecretKey**

轮换 Data API 的 SecretKey，不更改 PublishableKey、JWT 签名密钥或数据库角色的登录密码。响应不包含密钥明文。

Input: 

```
tccli makers RotateDatabaseCredential --cli-unfold-argument  \
    --ZoneId zone-3fkb*****afr \
    --DatabaseId makers-kb****xk \
    --CredentialType SECRET_KEY
```

Output: 
```
{
    "Response": {
        "DatabaseId": "makers-kb6***xk",
        "CredentialType": "SECRET_KEY",
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

