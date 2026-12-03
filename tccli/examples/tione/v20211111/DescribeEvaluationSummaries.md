**Example 1: 获取评测结果**



Input: 

```
tccli tione DescribeEvaluationSummaries --cli-unfold-argument  \
    --TrainTaskId train-106676219096430000
```

Output: 
```
{
    "Response": {
        "EvaluationSummaries": [
            {
                "TaskId": "foo",
                "EvaluationType": "foo",
                "CreateTime": "foo",
                "ObjectiveMetrics": [
                    {
                        "DatasetFilepath": "foo",
                        "Name": "foo",
                        "Value": 0
                    }
                ],
                "SubjectiveMetrics": [
                    {
                        "Value": 0
                    }
                ],
                "TaskName": "foo"
            }
        ],
        "RequestId": "foo"
    }
}
```

