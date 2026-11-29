**Example 1: 更新SQL脚本**



Input: 

```
tccli databuddy UpdateQuery --cli-unfold-argument  \
    --QueryId 831897538112569344 \
    --WorkspaceId 17697410068842890
```

Output: 
```
{
    "Response": {
        "Data": {
            "AppId": "251436191",
            "CreateTime": "1776147829",
            "CreateUserUin": "700002164618",
            "InchargeUserUin": "700002164618",
            "ParentFolderId": "805025383351402496",
            "Path": "/Workspace/pefer.sql",
            "Permissions": "[MANAGE]",
            "QueryId": "831897538112569344",
            "QueryName": "pefer.sql",
            "ReleaseStatus": false,
            "Status": "active",
            "Storage": {
                "Content": "",
                "StoragePath": "",
                "StorageType": 0
            },
            "UpdateTime": "1776147898",
            "UpdateUserUin": "700002164618",
            "WorkspaceId": "17697410068842890"
        },
        "RequestId": "86c8fdd2-ce7c-4fde-a79e-2069db97d2aa"
    }
}
```

**Example 2: 更新SQL脚本示例**



Input: 

```
tccli databuddy UpdateQuery --cli-unfold-argument  \
    --QueryId 872515267143819264 \
    --WorkspaceId 17697667906247629 \
    --QueryConfig.AdvanceConfig eyIzIjoiNCIsIjIyMiI6IjM0MzM0In0= \
    --QueryConfig.DefaultCatalog capi_no_delete_table \
    --QueryConfig.DefaultSchema capi_no_delete_schema \
    --QueryConfig.ExtraParams 额外参数json字符串 \
    --QueryConfig.Params eyIyMjIiOiIzNDMzNCJ9 \
    --QueryConfig.ResourceId res-0473a6c4 \
    --QueryConfig.SqlSyntax DORIS_SQL \
    --QueryConfig.ClusterId res-0473a6c4 \
    --Storage.Content c2VsZWN0ICogZnJvbSBjYXBpX25vX2RlbGV0ZV90YWJsZS5jYXBpX25vX2RlbGV0ZV9zY2hlbWEuY2FwaV9ub19kZWxldGVfdGFibGU7DQog \
    --Storage.StorageType 1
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
                "AdvanceConfig": "eyIzIjoiNCIsIjIyMiI6IjM0MzM0In0=",
                "DefaultCatalog": "capi_no_delete_table",
                "DefaultSchema": "capi_no_delete_schema",
                "ExtraParams": "额外参数json字符串",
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
            "UpdateTime": "1787823166",
            "UpdateUserUin": "700002164618",
            "WorkspaceId": "17697667906247629"
        },
        "RequestId": "31a480ae-60ba-43e5-bc60-cf4bb549e21b"
    }
}
```

