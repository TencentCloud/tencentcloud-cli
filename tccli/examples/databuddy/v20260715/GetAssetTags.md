**Example 1: GetAssetTags 示例**

查询资产标签示例

Input: 

```
tccli databuddy GetAssetTags --cli-unfold-argument  \
    --WorkspaceId 17678671667189298 \
    --QueryItems.0.AssetType TABLE \
    --QueryItems.0.AssetGuid test_guid
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "AssetGuid": "test_guid",
                    "AssetType": "TABLE",
                    "Tags": [
                        {
                            "IsDeleted": false,
                            "TagId": "6111",
                            "TagName": "",
                            "TagValue": "",
                            "TagValueId": "0",
                            "Type": 1
                        }
                    ]
                }
            ],
            "TotalCount": 1
        },
        "RequestId": "f4e6d86e-24b0-413f-9a10-43952cd6bda0"
    }
}
```

