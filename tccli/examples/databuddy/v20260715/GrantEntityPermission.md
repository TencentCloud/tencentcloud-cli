**Example 1: GrantEntityPermission**

授权实体权限

Input: 

```
tccli databuddy GrantEntityPermission --cli-unfold-argument  \
    --WorkspaceId 17663856806379896 \
    --Grants.0.PrincipalUin 700002206353 \
    --Grants.0.PrincipalType User \
    --Grants.0.EntityId res-f812a8f8 \
    --Grants.0.EntityType COMPUTE_RESOURCE \
    --Grants.0.Permission VIEW
```

Output: 
```
{
    "Response": {
        "Data": {
            "AllSuccess": true,
            "FailedItems": []
        },
        "RequestId": "f5f0c5e7-c38c-4959-88e7-be14e04d8382"
    }
}
```

