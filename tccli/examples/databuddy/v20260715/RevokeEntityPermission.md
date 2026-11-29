**Example 1: RevokeEntityPermission**

回收实体权限

Input: 

```
tccli databuddy RevokeEntityPermission --cli-unfold-argument  \
    --WorkspaceId 17663856806379896 \
    --Grants.0.PrincipalUin 700002206353 \
    --Grants.0.PrincipalType User \
    --Grants.0.EntityId res-f812a8f8 \
    --Grants.0.EntityType COMPUTE_RESOURCE \
    --Grants.0.Permission USE
```

Output: 
```
{
    "Response": {
        "Data": {
            "AllSuccess": true,
            "FailedItems": []
        },
        "RequestId": "ef370c9d-0dfa-43bd-aa18-5cb1e979257a"
    }
}
```

