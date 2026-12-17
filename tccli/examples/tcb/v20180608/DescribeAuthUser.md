**Example 1: 查询用户详情**

查询用户详情

Input: 

```
tccli tcb DescribeAuthUser --cli-unfold-argument  \
    --EnvId **test****d***n*******d42a4 \
    --Id f4733a9f-7378-4894-b2b0-8879776a9569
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
            "Phone": "86169*****739",
            "PhoneConfirmedAt": "2026-08-21T06:31:37Z",
            "Role": "authenticated",
            "UpdatedAt": "2026-08-21T06:31:37Z",
            "UserMetadata": "**"
        },
        "RequestId": "4b0e074d-29e3-4efe-bdad-fc0951bfe79d"
    }
}
```

