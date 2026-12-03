**Example 1: 修改主观评测任务标签**



Input: 

```
tccli tione ModifySubevalTags --cli-unfold-argument  \
    --TaskId eval-s12345678 \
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

