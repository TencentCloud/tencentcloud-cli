**Example 1: 锁定账号**



Input: 

```
tccli cdb LockAccount --cli-unfold-argument  \
    --InstanceId cdb-a9wg1kdn \
    --Accounts.0.User wyang_test \
    --Accounts.0.Host %
```

Output: 
```
{
    "Response": {
        "RequestId": "5dd8b6f3-4613-4fd1-b517-ba623d5c56c3"
    }
}
```

