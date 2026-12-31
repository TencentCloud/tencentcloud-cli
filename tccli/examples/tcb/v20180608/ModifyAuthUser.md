**Example 1: 修改用户登录邮箱**

修改用户登录邮箱

Input: 

```
tccli tcb ModifyAuthUser --cli-unfold-argument  \
    --EnvId gqtest002-d5gqncfvz449d42a4 \
    --Id f4733a9f-7378-4894-b2b0-8879776a9569 \
    --Email yunapi-u-alt-1786959203723@test.com
```

Output: 
```
{
    "Response": {
        "User": {
            "AUD": "authenticated",
            "AppMetadata": "{\"provider\":\"phone\",\"providers\":[\"phone\"]}",
            "ConfirmedAt": "2026-08-21T06:31:37Z",
            "CreatedAt": "2026-08-21T06:31:37Z",
            "Email": "yunapi-u-alt-1786959203723@test.com",
            "Id": "f4733a9f-7378-4894-b2b0-8879776a9569",
            "Identities": [
                {
                    "CreatedAt": "2026-08-21T06:31:37Z",
                    "Id": "f4733a9f-7378-4894-b2b0-8879776a9569",
                    "IdentityData": "{\"email_verified\":false,\"phone\":\"8616959203739\",\"phone_verified\":false,\"sub\":\"f4733a9f-7378-4894-b2b0-8879776a9569\"}",
                    "IdentityId": "5ca9757a-1dcd-41a8-beff-765710f39912",
                    "LastSignInAt": "2026-08-21T06:31:37Z",
                    "Provider": "phone",
                    "UpdatedAt": "2026-08-21T06:31:37Z",
                    "UserId": "f4733a9f-7378-4894-b2b0-8879776a9569"
                }
            ],
            "IsAnonymous": false,
            "Phone": "**169****3739",
            "PhoneConfirmedAt": "2026-08-21T06:31:37Z",
            "Role": "authenticated",
            "UpdatedAt": "2026-08-21T07:29:28Z",
            "UserMetadata": "**"
        },
        "RequestId": "7b0d3670-718f-4b00-bf0d-55ee553d4ebb"
    }
}
```

