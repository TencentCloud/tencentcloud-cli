**Example 1: 恢复确认注册默认邮件模板**

恢复确认注册默认邮件模板

Input: 

```
tccli tcb ModifyAuthEmailTemplate --cli-unfold-argument  \
    --EnvId gqtest002-d5gqncfvz449d42a4 \
    --Template confirmation
```

Output: 
```
{
    "Response": {
        "RequestId": "dd2d73d0-76e7-49c4-bb5b-13bd88bd12aa"
    }
}
```

