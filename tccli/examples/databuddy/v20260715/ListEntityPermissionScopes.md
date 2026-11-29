**Example 1: ListEntityPermissionScopes**

查询实体权限类型

Input: 

```
tccli databuddy ListEntityPermissionScopes --cli-unfold-argument  \
    --EntityType FILE \
    --WorkspaceId 1
```

Output: 
```
{
    "Response": {
        "Data": {
            "Permissions": [
                "MANAGE"
            ]
        },
        "RequestId": "cdad224c-3a24-40f3-b937-22ad9acd2ec2"
    }
}
```

