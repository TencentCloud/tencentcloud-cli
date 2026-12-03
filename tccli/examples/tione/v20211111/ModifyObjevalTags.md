**Example 1: 修改客观评测任务标签**



Input: 

```
tccli tione ModifyObjevalTags --cli-unfold-argument  \
    --TaskId eval-o12345678 \
    --Tags.0.TagKey evaluation-group \
    --Tags.0.TagValue llmeval
```

Output: 
```
{
    "Response": {
        "RequestId": "requestid"
    }
}
```

