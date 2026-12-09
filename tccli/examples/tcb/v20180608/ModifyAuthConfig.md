**Example 1: 修改Auth邮箱配置**

修改Auth邮箱配置

Input: 

```
tccli tcb ModifyAuthConfig --cli-unfold-argument  \
    --EnvId **test***-d5*************a4 \
    --Config.SmtpAdminEmail admin@example.com \
    --Config.SmtpHeaders {"X-Test-Header":"yunapi"} \
    --Config.SmtpHost smtp-yunapi-1709.test.com \
    --Config.SmtpLoggingEnabled True \
    --Config.SmtpMaxFrequency 60 \
    --Config.SmtpPass passwd-yunapi-1709 \
    --Config.SmtpPort 587 \
    --Config.SmtpSenderName cloudbase-auth-yunapi \
    --Config.SmtpUser smtpuser
```

Output: 
```
{
    "Response": {
        "RequestId": "a3dffa80-0239-42c9-a923-266ba3f0e669"
    }
}
```

