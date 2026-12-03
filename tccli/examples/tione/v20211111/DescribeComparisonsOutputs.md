**Example 1: 下载对比结果**



Input: 

```
tccli tione DescribeComparisonsOutputs --cli-unfold-argument  \
    --ObjectiveEvaluationIds eval-o1 eval-o2 \
    --SubjectiveEvaluationIds eval-s1 eval-s2 \
    --EvaluationSuites mmlu ceval \
    --SubjectiveDatasets.0.Id cfs-123 \
    --SubjectiveDatasets.0.Path /eval/s \
    --ModelsForObjevals.0.TaskId eval-o1 \
    --ModelsForObjevals.0.ModelIndex 0 \
    --ModelsForObjevals.1.TaskId eval-o2 \
    --ModelsForObjevals.1.ModelIndex 1 \
    --ModelsForSubevals.0.TaskId eval-s1 \
    --ModelsForSubevals.0.ModelIndex 0 \
    --ModelsForSubevals.1.TaskId eval-s1 \
    --ModelsForSubevals.1.ModelIndex 1
```

Output: 
```
{
    "Response": {
        "DownloadURL": "foo",
        "RequestId": "foo"
    }
}
```

