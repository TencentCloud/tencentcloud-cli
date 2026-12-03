**Example 1: 获取打分模板输入提示**



Input: 

```
tccli tione DescribeJudgeTemplateHints --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "RequestId": "foo",
        "Hints": [
            {
                "Hint": "question",
                "Description": "问题"
            }
        ]
    }
}
```

