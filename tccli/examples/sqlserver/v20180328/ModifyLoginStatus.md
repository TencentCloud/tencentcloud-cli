**Example 1: 查询权限**



Input: 

```
tccli sqlserver ModifyLoginStatus --cli-unfold-argument  \
    --InstanceId mssql-9yefamu9 \
    --AccountSet Login1 \
    --LoginStatus enable
```

Output: 
```
{
    "Response": {
        "RequestId": "17f30165-2d7b-4be9-8c83-06d4db8c25cb"
    }
}
```

