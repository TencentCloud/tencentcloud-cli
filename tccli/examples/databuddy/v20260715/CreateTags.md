**Example 1: 创建标签**

创建标签

Input: 

```
tccli databuddy CreateTags --cli-unfold-argument  \
    --WorkspaceId 17678671667189298 \
    --Tags.0.Name ringlwu_tag_0814_01 \
    --Tags.0.Description 测试标签 \
    --Tags.0.Control 1 \
    --Tags.0.TagValues.0.TagValue big \
    --Tags.0.TagValues.0.Weight 10 \
    --Tags.0.Type 2 \
    --Tags.0.SourceType 2 \
    --Shared False
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "ErrorCode": "",
                    "ErrorMessage": "",
                    "IsNewAdd": false,
                    "Result": 1,
                    "TagId": "5836",
                    "TagName": "ringlwu_tag_0814_01",
                    "TagValues": [
                        {
                            "ErrorCode": "",
                            "ErrorMessage": "",
                            "IsNewAdd": false,
                            "Result": 1,
                            "TagValue": "big",
                            "TagValueId": "5885"
                        }
                    ]
                }
            ],
            "Message": "创建成功",
            "TagIds": [
                "5836"
            ],
            "Tags": [
                {
                    "TagId": "5836",
                    "TagValueIds": [
                        "5885"
                    ]
                }
            ]
        },
        "RequestId": "397296ae-3ba8-4b9f-9ca3-e3a0023f0adb"
    }
}
```

