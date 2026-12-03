**Example 1: 创建客观评测草稿**

新增草稿

Input: 

```
tccli tione CreateObjectiveEvaluationDraft --cli-unfold-argument  \
    --Name foo \
    --Content YOUR_CONTENT
```

Output: 
```
{
    "Response": {
        "TaskId": "eval-o2",
        "RequestId": "foo"
    }
}
```

