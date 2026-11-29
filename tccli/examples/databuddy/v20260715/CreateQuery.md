**Example 1: 创建SQL脚本**



Input: 

```
tccli databuddy CreateQuery --cli-unfold-argument  \
    --QueryName ives1.sql \
    --WorkspaceId 17623497097012366 \
    --ParentFolderId 871064252303982592
```

Output: 
```
{
    "Response": {
        "Data": {
            "AppId": "251436191",
            "CreateTime": "1785486027",
            "CreateUserUin": "700002164618",
            "InchargeUserUin": "700002164618",
            "ParentFolderId": "871064252303982592",
            "Path": "/Workspace/ivesjcjiang/ives1.sql",
            "Permissions": "[MANAGE]",
            "QueryConfig": {
                "AdvanceConfig": "",
                "DefaultCatalog": "",
                "DefaultSchema": "",
                "ExtraParams": "",
                "Params": "",
                "ResourceId": ""
            },
            "QueryId": "871064780018728960",
            "QueryName": "ives1.sql",
            "ReleaseStatus": false,
            "Status": "active",
            "Storage": {
                "Content": "",
                "StoragePath": "",
                "StorageType": 0
            },
            "UpdateTime": "1785486027",
            "UpdateUserUin": "700002164618",
            "WorkspaceId": "17623497097012366"
        },
        "RequestId": "594176a9-2a2e-458d-9e2e-3d5bb8d66ba6"
    }
}
```

