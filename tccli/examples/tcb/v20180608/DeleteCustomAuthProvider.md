**Example 1: 删除SAML身份源**

删除SAML身份源

Input: 

```
tccli tcb DeleteCustomAuthProvider --cli-unfold-argument  \
    --EnvId env-test123 \
    --Identifier AuthingSaml \
    --Type saml
```

Output: 
```
{
    "Response": {
        "RequestId": "3fa71c5c-c767-4d38-9daa-71321921799e"
    }
}
```

**Example 2: 删除自定义OAuth Provider**



Input: 

```
tccli tcb DeleteCustomAuthProvider --cli-unfold-argument  \
    --EnvId postgresqltest-env0001aaaa0001 \
    --Identifier custom:corp-idp
```

Output: 
```
{
    "Response": {
        "RequestId": "eb985f06-ebb2-4d1f-a224-2f5bdc0c4eb4"
    }
}
```

