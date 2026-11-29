**Example 1: 示例**



Input: 

```
tccli live DescribeCustomDictTemplate --cli-unfold-argument  \
    --TemplateId 3487
```

Output: 
```
{
    "Response": {
        "CustomDictTemplate": {
            "CreateTime": "2025-07-03 16:09:02",
            "Description": "DescriptionTest",
            "Name": "termbase001",
            "Reversible": false,
            "Source": "zh",
            "Target": "en",
            "TemplateId": 3487,
            "TermBase": "term-8fe52b82d9d725db5651",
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
        "RequestId": "3b842e88-cb50-4c2f-9933-52fb4f5e98a3"
    }
}
```

