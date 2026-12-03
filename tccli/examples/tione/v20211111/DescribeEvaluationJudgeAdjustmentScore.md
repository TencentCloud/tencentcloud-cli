**Example 1: 获取指标调试的异步打分：创建异步请求**



Input: 

```
tccli tione DescribeEvaluationJudgeAdjustmentScore --cli-unfold-argument  \
    --ScoringInputs.0.Data {"messages:"[{"role":"user","content":"hi!"}]} \
    --ScoringInputs.0.Responses {"messages:"[{"role":"user","content":"hi!"}]}
```

Output: 
```
{
    "Response": {
        "RequestId": "requestid"
    }
}
```

