**Example 1: 获取SQL脚本详情**



Input: 

```
tccli databuddy GetQuery --cli-unfold-argument  \
    --WorkspaceId 17697667906247629 \
    --QueryId 872515267143819264
```

Output: 
```
{
    "Response": {
        "Data": {
            "AppId": "251436191",
            "CreateTime": "1785831850",
            "CreateUserUin": "700002164618",
            "InchargeUserUin": "700002164618",
            "ParentFolderId": "805133524604895232",
            "Path": "/Workspace/bbbbnnnn.sql",
            "Permissions": "[MANAGE]",
            "QueryConfig": {
                "AdvanceConfig": "",
                "DefaultCatalog": "capi_no_delete_table",
                "DefaultSchema": "capi_no_delete_schema",
                "ExtraParams": "",
                "Params": "eyIyMjIiOiIzNDMzNCJ9",
                "ResourceId": "res-0473a6c4"
            },
            "QueryId": "872515267143819264",
            "QueryName": "bbbbnnnn.sql",
            "ReleaseStatus": false,
            "Status": "active",
            "Storage": {
                "Content": "",
                "StoragePath": "",
                "StorageType": 0
            },
            "UpdateTime": "1785833782",
            "UpdateUserUin": "700002164618",
            "WorkspaceId": "17697667906247629"
        },
        "RequestId": "74fafb75-98d8-475a-a9d4-fc20f335c4b0"
    }
}
```

