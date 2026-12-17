**Example 1: 查询用户列表**

查询用户列表

Input: 

```
tccli tcb DescribeAuthUsers --cli-unfold-argument  \
    --EnvId **test002-d5gqncfvz449d42a4 \
    --PageNumber 1 \
    --PageSize 10
```

Output: 
```
{
    "Response": {
        "TotalCount": 4,
        "UserSet": [
            {
                "AUD": "authenticated",
                "AppMetadata": "{\"provider\":\"email\",\"providers\":[\"email\"]}",
                "ConfirmedAt": "2026-08-21T08:01:17Z",
                "CreatedAt": "2026-08-21T08:01:16Z",
                "Email": "*****18418@***com",
                "EmailConfirmedAt": "2026-08-21T08:01:17Z",
                "Id": "c8ec8fea-e9af-49e3-8a5d-010f9608efd5",
                "Identities": null,
                "IsAnonymous": false,
                "LastSignInAt": "2026-08-25T07:28:14Z",
                "Phone": "",
                "RecoverySentAt": "2026-08-25T08:43:55Z",
                "Role": "authenticated",
                "UpdatedAt": "2026-08-25T08:43:55Z",
                "UserMetadata": "{\"email_verified\":true,\"scene\":\"create\",\"username\":\"yunapi-user\"}"
            }
        ],
        "RequestId": "3823cfa8-1a96-4a88-a211-c7880d5cdf07"
    }
}
```

