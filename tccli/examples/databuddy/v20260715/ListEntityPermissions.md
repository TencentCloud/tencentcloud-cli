**Example 1: ListEntityPermissions**

查询实体已授权列表

Input: 

```
tccli databuddy ListEntityPermissions --cli-unfold-argument  \
    --WorkspaceId 17663856806379896 \
    --EntityId res-f812a8f8 \
    --EntityType COMPUTE_RESOURCE \
    --PageNumber 1 \
    --PageSize 1
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "IsAdmin": false,
                    "IsInherit": false,
                    "IsOwner": false,
                    "Permission": "EDIT",
                    "PrincipalName": "abelteng",
                    "PrincipalType": "User",
                    "PrincipalUin": "700002206335"
                }
            ],
            "PageNumber": 1,
            "PageSize": 10,
            "TotalCount": 6,
            "TotalPageNumber": 1
        },
        "RequestId": "87d6b290-22d7-45e5-84a3-b10ffac43d23"
    }
}
```

