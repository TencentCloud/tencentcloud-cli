**Example 1: GetTags**

批量查询标签名称和值 示例

Input: 

```
tccli databuddy GetTags --cli-unfold-argument  \
    --WorkspaceId 17697667906247629 \
    --QueryItems.0.TagId 359 \
    --QueryItems.0.TagValueIds 278
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "TagId": "359",
                    "TagName": "数据安全",
                    "TagValues": [
                        {
                            "TagValue": "标签值",
                            "TagValueId": "278"
                        }
                    ]
                }
            ],
            "Message": "查询成功"
        },
        "RequestId": "acc40a3c-57d9-41a4-b504-9915e3043b91"
    }
}
```

