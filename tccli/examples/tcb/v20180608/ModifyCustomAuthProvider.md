**Example 1: 修改SAML身份源**

修改SAML身份源

Input: 

```
tccli tcb ModifyCustomAuthProvider --cli-unfold-argument  \
    --EnvId env-123 \
    --Identifier AuthingSaml \
    --AttributeMapping {"email":"email","name":"name"} \
    --Enabled True \
    --MetadataXml <md:EntityDescriptor ...></md:EntityDescriptor>
```

Output: 
```
{
    "Response": {
        "Provider": {
            "CreatedAt": "2026-10-21T12:29:04Z",
            "Enabled": false,
            "Id": "9a135019-e621-4e57-88d2-8122e220beac",
            "Identifier": "AuthingSaml",
            "Saml": {
                "AttributeMapping": "",
                "EntityId": "https://xxx.authing.cn",
                "MetadataXml": "<md:EntityDescriptor ....../md:EntityDescriptor>"
            },
            "UpdatedAt": "2026-10-21T12:29:04Z"
        },
        "RequestId": "fb9475cf-5888-47b6-b848-1ac65061c842"
    }
}
```

**Example 2: 禁用自定义Provider**

禁用自定义Provider

Input: 

```
tccli tcb ModifyCustomAuthProvider --cli-unfold-argument  \
    --EnvId **test002-********z449d42a4 \
    --Identifier custom:yunapi-1604 \
    --Enabled False
```

Output: 
```
{
    "Response": {
        "Provider": {
            "AcceptableClientIds": [],
            "AttributeMapping": "**",
            "AuthorizationParams": "**",
            "AuthorizationUrl": "https://example.com/oauth/authorize",
            "ClientId": "yunapi-client-id",
            "CreatedAt": "2026-08-27T08:04:32Z",
            "EmailOptional": false,
            "Enabled": false,
            "Id": "f3d4065f-197e-4e12-b5e5-44863b8a0b66",
            "Identifier": "custom:yunapi-1604",
            "Name": "YunAPI OAuth2 Provider",
            "ProviderType": "oauth2",
            "Scopes": [
                "openid"
            ],
            "SkipNonceCheck": false,
            "TokenUrl": "https://example.com/oauth/token",
            "UpdatedAt": "2026-08-27T09:00:39Z",
            "UserInfoUrl": "https://example.com/oauth/userinfo"
        },
        "RequestId": "652b5b7c-8ed1-4e23-a307-61a3fcca786b"
    }
}
```

