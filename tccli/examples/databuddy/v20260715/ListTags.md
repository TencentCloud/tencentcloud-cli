**Example 1: ListTags 示例**

查询标签列表示例

Input: 

```
tccli databuddy ListTags --cli-unfold-argument  \
    --WorkspaceId 17697667906247629 \
    --TagIds 359
```

Output: 
```
{
    "Response": {
        "Data": {
            "Items": [
                {
                    "Control": 1,
                    "CreateTime": "1785642635",
                    "CreateUserUin": "wedata30-dev@tencent.com",
                    "Description": "用于数据安全字段",
                    "ModifyTime": "1785642635",
                    "SecurityTypes": [],
                    "SourceType": 2,
                    "TagId": "359",
                    "TagName": "数据安全",
                    "TagValues": [
                        {
                            "CreateTime": "1785652500",
                            "CreateUserUin": "700002164618",
                            "ModifyTime": "1785652500",
                            "TagId": "359",
                            "TagValue": "标签值",
                            "TagValueId": "278",
                            "UpdateUserUin": "700002164618",
                            "Weight": 1
                        }
                    ],
                    "Type": 2,
                    "UpdateUserUin": "wedata30-dev@tencent.com",
                    "WorkspaceId": "17697667906247629"
                },
                {
                    "Control": 1,
                    "CreateTime": "1785642700",
                    "CreateUserUin": "700002164618",
                    "Description": "手机号脱敏标签",
                    "MaskPolicy": {
                        "BindTime": "1735689600000",
                        "PolicyId": "17676143448574812",
                        "PolicyName": "my_mask_policy"
                    },
                    "ModifyTime": "1785642700",
                    "SecurityTypes": [
                        "PII"
                    ],
                    "SourceType": 2,
                    "TagId": "360",
                    "TagName": "手机号",
                    "TagValues": [],
                    "Type": 4,
                    "UpdateUserUin": "700002164618",
                    "WorkspaceId": "17697667906247629"
                }
            ],
            "Message": "查询成功",
            "PageNumber": 1,
            "PageSize": 10,
            "TotalCount": 2,
            "TotalPageNumber": 1
        },
        "RequestId": "2d771135-2a62-4fbd-89a7-1bbe29c26b88"
    }
}
```

