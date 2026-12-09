**Example 1: 查询Auth配置**

查询Auth配置

Input: 

```
tccli tcb DescribeAuthConfig --cli-unfold-argument  \
    --EnvId **test002-**********49d42a4
```

Output: 
```
{
    "Response": {
        "Config": {
            "SmtpAdminEmail": "admin@example.com",
            "SmtpHeaders": "{\"X-Test-Header\":\"yunapi\"}",
            "SmtpHost": "smtp-yunapi-1709.test.com",
            "SmtpLoggingEnabled": true,
            "SmtpMaxFrequency": 60,
            "SmtpPass": "******",
            "SmtpPort": 587,
            "SmtpSenderName": "cloudbase-auth-yunapi",
            "SmtpUser": "smtpuser"
        },
        "Version": 1,
        "RequestId": "82ef5f9d-0be9-4533-a2db-81d57cd31ea4"
    }
}
```

