**Example 1: ListEntityTypeMetas**

查询实体类型元数据

Input: 

```
tccli databuddy ListEntityTypeMetas --cli-unfold-argument  \
    --WorkspaceId 1 \
    --SceneType 1
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "DisplayName": "文件夹",
                    "EntityType": "FOLDER"
                }
            ]
        },
        "RequestId": "8e38b8b9-2c81-4ff9-9088-cca251c243ec"
    }
}
```

