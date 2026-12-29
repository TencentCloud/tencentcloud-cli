**Example 1: 解锁账号**



Input: 

```
tccli cdb UnlockAccount --cli-unfold-argument  \
    --InstanceId cdb-a9wg1kdn \
    --Accounts.0.User wyang_test \
    --Accounts.0.Host %
```

Output: 
```
{
    "Response": {
        "RequestId": "b3dff056-520e-4f07-bb7e-fec2ff98e291"
    }
}
```

