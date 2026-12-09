**Example 1: 创建自定义Provider**

创建自定义Provider

Input: 

```
tccli tcb CreateCustomAuthProvider --cli-unfold-argument  \
    --EnvId **test002-********z449d42a4 \
    --ProviderType oauth2 \
    --Identifier custom:yunapi-1604 \
    --Name YunAPI OAuth2 Provider \
    --ClientId yunapi-client-id \
    --ClientSecret yunapi-client-secret-plain \
    --Scopes openid \
    --Enabled True \
    --AuthorizationUrl https://example.com/oauth/authorize \
    --TokenUrl https://example.com/oauth/token \
    --UserInfoUrl https://example.com/oauth/userinfo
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
            "Enabled": true,
            "Id": "f3d4065f-197e-4e12-b5e5-44863b8a0b66",
            "Identifier": "custom:yunapi-1604",
            "Name": "YunAPI OAuth2 Provider",
            "ProviderType": "oauth2",
            "Scopes": [
                "openid"
            ],
            "SkipNonceCheck": false,
            "TokenUrl": "https://example.com/oauth/token",
            "UpdatedAt": "2026-08-27T08:04:32Z",
            "UserInfoUrl": "https://example.com/oauth/userinfo"
        },
        "RequestId": "9c07e394-b07a-4c90-9dc4-223eedc1876b"
    }
}
```

**Example 2: 创建自定义SAML身份源**

创建SAML类型的自定义provider

Input: 

```
tccli tcb CreateCustomAuthProvider --cli-unfold-argument  \
    --EnvId env-test123 \
    --ProviderType saml \
    --Identifier AuthingSaml \
    --AttributeMapping {"email":"email","name":"name"} \
    --Enabled True \
    --MetadataXml <md:EntityDescriptor...</md:EntityDescriptor>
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
        "RequestId": "7e81b2fe-3e1c-4c78-9d09-36b6c25e0ec1"
    }
}
```

