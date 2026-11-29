**Example 1: 示例**



Input: 

```
tccli live DescribeCustomDictTemplates --cli-unfold-argument  \
    --PageNum 1 \
    --PageSize 10
```

Output: 
```
{
    "Response": {
        "CustomDictTemplates": [
            {
                "CreateTime": "2025-07-03 16:09:02",
                "Description": "DescriptionTest",
                "Name": "termbase001",
                "Reversible": false,
                "Source": "zh",
                "Target": "en",
                "TemplateId": 3487,
                "TermBase": "",
                "TermPhrase": [
                    {
                        "Source": "计算机",
                        "Target": "computer"
                    },
                    {
                        "Source": "世界",
                        "Target": "world"
                    }
                ],
                "Type": "term",
                "UpdateTime": "2025-07-03 20:15:50",
                "WordList": ""
            },
            {
                "CreateTime": "2025-07-03 11:29:31",
                "Description": "",
                "Name": "termtest01",
                "TemplateId": 3486,
                "Type": "term",
                "UpdateTime": "2025-07-03 11:29:31",
                "WordList": ""
            }
        ],
        "RequestId": "9d8119ab-5ca0-4d65-846e-6810fa2808cd"
    }
}
```

