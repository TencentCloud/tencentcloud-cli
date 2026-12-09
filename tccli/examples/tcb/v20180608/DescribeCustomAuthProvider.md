**Example 1: 查询自定义OAuth Provider**



Input: 

```
tccli tcb DescribeCustomAuthProvider --cli-unfold-argument  \
    --EnvId po********test-env**********01 \
    --Identifier custom:corp-idp
```

Output: 
```
{
    "Response": {
        "Provider": {
            "Identifier": "custom:corp-idp",
            "ProviderType": "oidc"
        },
        "RequestId": "eb985f06-ebb2-4d1f-a224-2f5bdc0c4eb4"
    }
}
```

