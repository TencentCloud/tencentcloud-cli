**Example 1: 恢复计划删除中的凭据**

恢复当前账号下计划删除中的指定凭据。

Input: 

```
tccli ssm RestoreSecret --cli-unfold-argument  \
    --SecretName lzctestss
```

Output: 
```
{
    "Response": {
        "RequestId": "bf199317-0d31-4dba-a5e7-217dc37df2d4",
        "SecretName": "lzctestss"
    }
}
```

