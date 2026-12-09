**Example 1: 删除认证用户**

删除认证用户

Input: 

```
tccli tcb DeleteAuthUser --cli-unfold-argument  \
    --EnvId postgresqltest-env0001aaaa0001 \
    --Ids uuid-1 uuid-2 \
    --ShouldSoftDelete True
```

Output: 
```
{
    "Response": {
        "SuccessCount": 2,
        "FailedCount": 0,
        "RequestId": "eb985f06-ebb2-4d1f-a224-2f5bdc0c4eb4"
    }
}
```

