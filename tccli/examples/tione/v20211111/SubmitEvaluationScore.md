**Example 1: SubmitEvaluationScore**

对在线服务的回复进行打分接口

Input: 

```
tccli tione SubmitEvaluationScore --cli-unfold-argument  \
    --TaskId eval-sad3ts22mfs \
    --Index 1 \
    --Scores 1 1 4
```

Output: 
```
{
    "Response": {
        "Index": 1,
        "RequestId": "423f9fb2-5552-42ba-9a8f-7d19818d29b0",
        "Scores": [
            1,
            1,
            4
        ],
        "TaskId": "eval-sad3ts22mfs"
    }
}
```

