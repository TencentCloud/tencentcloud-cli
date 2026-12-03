**Example 1: 获取指标调试待评测服务响应：创建异步请求**



Input: 

```
tccli tione DescribeEvaluationJudgeAdjustmentResponse --cli-unfold-argument  \
    --Model.PublicAlgo.GroupName Llama3 系列模型 \
    --Model.PublicAlgo.PublicAlgoVersionId llama3_8b-v1 \
    --Model.PublicAlgo.Version v1 \
    --Model.PublicAlgo.PublicAlgoGroupId llama3_8b \
    --Data {"messages:"[{"role":"user","content":"hi!"}]}
```

Output: 
```
{
    "Response": {
        "RequestId": "foo2"
    }
}
```

