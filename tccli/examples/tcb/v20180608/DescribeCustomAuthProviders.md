**Example 1: 列出自定义OAuth Providers**

列出自定义OAuth Providers

Input: 

```
tccli tcb DescribeCustomAuthProviders --cli-unfold-argument  \
    --EnvId **test*********cfvz449d42a4
```

Output: 
```
{
    "Response": {
        "Providers": [
            {
                "AcceptableClientIds": [
                    "oauth2-client-id"
                ],
                "AttributeMapping": "{\"avatar_url\":\"$.picture\",\"email\":\"$.email\",\"name\":\"$.name\"}",
                "AuthorizationParams": "{\"access_type\":\"offline\",\"prompt\":\"consent\"}",
                "AuthorizationUrl": "https://example.com/oauth/authorize",
                "ClientId": "oauth2-client-id",
                "CreatedAt": "2026-08-27T08:54:55Z",
                "EmailOptional": true,
                "Enabled": true,
                "Id": "99aca31f-b69b-4b88-a888-356df017d7cb",
                "Identifier": "custom:oauth2-full",
                "JwksUri": "https://example.com/oauth/jwks",
                "Name": "OAuth2 Full Params Provider",
                "ProviderType": "oauth2",
                "Scopes": [
                    "openid"
                ],
                "SkipNonceCheck": false,
                "TokenUrl": "https://example.com/oauth/token",
                "UpdatedAt": "2026-08-27T08:54:55Z",
                "UserInfoUrl": "https://example.com/oauth/userinfo"
            }
        ],
        "RequestId": "aa56fcec-5dad-4cef-b3da-372850c314f3"
    }
}
```

