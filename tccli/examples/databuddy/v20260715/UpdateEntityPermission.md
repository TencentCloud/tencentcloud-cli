**Example 1: UpdateEntityPermission**

更新实体权限

Input: 

```
tccli databuddy UpdateEntityPermission --cli-unfold-argument  \
    --WorkspaceId 17663856806379896 \
    --Grants.0.PrincipalUin 700002206353 \
    --Grants.0.PrincipalType User \
    --Grants.0.EntityId res-f812a8f8 \
    --Grants.0.EntityType COMPUTE_RESOURCE \
    --Grants.0.Permission MANAGE
```

Output: 
```
{
    "Response": {
        "Data": {
            "AllSuccess": true,
            "FailedItems": []
        },
        "RequestId": "5ada1a0b-13f5-44ee-b1c9-94cab17ad277"
    }
}
```

