**Example 1: 用手机号创建用户**

用手机号开通用户，手机号已确认使其创建即可用。

Input: 

```
tccli tcb CreateAuthUser --cli-unfold-argument  \
    --EnvId **test*****************42a4 \
    --Phone +86169****3739 \
    --PhoneConfirm True \
    --UserMetadata {"username": "yu*******er", "scene": "create"}
```

Output: 
```
{
    "Response": {
        "User": {
            "AUD": "authenticated",
            "AppMetadata": "{\"provider\":\"phone\",\"providers\":[\"phone\"]}",
            "CreatedAt": "2026-08-21T06:31:37Z",
            "Email": "",
            "Id": "f4733a9f-7378-4894-b2b0-8879776a9569",
            "Identities": [
                {
                    "CreatedAt": "2026-08-21T06:31:37Z",
                    "Id": "f4733a9f-7378-4894-b2b0-8879776a9569",
                    "IdentityData": "{\"email_verified\":false,\"phone\":\"86169****3739\",\"phone_verified\":false,\"sub\":\"f4733a9f-7378-4894-b2b0-8879776a9569\"}",
                    "IdentityId": "5ca9757a-1dcd-41a8-beff-765710f39912",
                    "LastSignInAt": "2026-08-21T06:31:37Z",
                    "Provider": "phone",
                    "UpdatedAt": "2026-08-21T06:31:37Z",
                    "UserId": "f4733a9f-7378-4894-b2b0-8879776a9569"
                }
            ],
            "IsAnonymous": false,
            "Phone": "86169****3739",
            "PhoneConfirmedAt": "2026-08-21T06:31:37Z",
            "Role": "authenticated",
            "UpdatedAt": "2026-08-21T06:31:37Z",
            "UserMetadata": "**"
        },
        "RequestId": "de8ada29-1cd8-42ff-9ac7-2fefcb2b96d5"
    }
}
```

**Example 2: 用邮箱创建用户**

用「邮箱 + 密码」直接创建用户，邮箱自动确认使其创建即可用，跳过发验证邮件的流程。

Input: 

```
tccli tcb CreateAuthUser --cli-unfold-argument  \
    --EnvId **test*****************50c5d \
    --Email yun*********************est.com \
    --Password P@ssword1234! \
    --EmailConfirm True \
    --UserMetadata {"username": "yunapi-user", "scene": "create"}
```

Output: 
```
{
    "Response": {
        "User": {
            "AUD": "authenticated",
            "AppMetadata": "{\"provider\":\"email\",\"providers\":[\"email\"]}",
            "CreatedAt": "2026-08-17T13:16:45Z",
            "Email": "yun********************test.com",
            "EmailConfirmedAt": "2026-08-17T13:16:46Z",
            "Id": "35aed415-db6b-4213-9114-532db1bcd6da",
            "Identities": [
                {
                    "CreatedAt": "2026-08-17T13:16:45Z",
                    "Email": "yunapi-u-1786959203741@test.com",
                    "Id": "35aed415-db6b-4213-9114-532db1bcd6da",
                    "IdentityData": "{\"email\":**y*************592**********.com\",\"email_verified\":false,\"phone_verified\":false,\"sub\":\"35aed415-db6b-4213-9114-532db1bcd6da\"}",
                    "IdentityId": "651426b3-a96c-47e6-8220-ee5e968d3d46",
                    "LastSignInAt": "2026-08-17T13:16:45Z",
                    "Provider": "email",
                    "UpdatedAt": "2026-08-17T13:16:45Z",
                    "UserId": "35aed415-db6b-4213-9114-532db1bcd6da"
                }
            ],
            "IsAnonymous": false,
            "Phone": "",
            "Role": "authenticated",
            "UpdatedAt": "2026-08-17T13:16:46Z",
            "UserMetadata": "{\"email_verified\":true,\"scene\":\"create\",\"username\":\"yunapi-user\"}"
        },
        "RequestId": "3f91cb76-2fbd-44c9-a3c5-3d3d8b0add11"
    }
}
```

