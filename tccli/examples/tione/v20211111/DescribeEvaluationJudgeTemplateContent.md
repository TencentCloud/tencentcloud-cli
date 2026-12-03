**Example 1: 获取评测打分模板内容**



Input: 

```
tccli tione DescribeEvaluationJudgeTemplateContent --cli-unfold-argument  \
    --TemplateId eval-t1 \
    --Type USER
```

Output: 
```
{
    "Response": {
        "Content": "question: {{ question }}",
        "RequestId": "foo"
    }
}
```

