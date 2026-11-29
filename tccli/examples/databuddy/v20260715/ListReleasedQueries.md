**Example 1: 获取已发布的SQL脚本列表**



Input: 

```
tccli databuddy ListReleasedQueries --cli-unfold-argument  \
    --WorkspaceId 17697410068842890
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "NodePath": "/Workspace/Users/wedata30-dev@tencent.com@700002164618/aaa.sql",
                    "QueryConfig": {
                        "AdvanceConfig": "",
                        "DefaultCatalog": "",
                        "DefaultSchema": "",
                        "ExtraParams": "",
                        "Params": "e30=",
                        "ResourceId": ""
                    },
                    "QueryId": "819579790470070272",
                    "QueryName": "aaa.sql",
                    "VersionId": "827193273070493696"
                }
            ],
            "PageNumber": 1,
            "PageSize": 10,
            "TotalCount": "17",
            "TotalPageNumber": "2"
        },
        "RequestId": "beda904a-bdf2-49cf-9f31-0be4af2d92d6"
    }
}
```

