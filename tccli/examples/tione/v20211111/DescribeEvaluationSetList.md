**Example 1: DescribeEvaluationSetList**



Input: 

```
tccli tione DescribeEvaluationSetList --cli-unfold-argument  \
    --Source BUILT_IN
```

Output: 
```
{
    "Response": {
        "EvaluationSetList": [
            {
                "AdministratorList": [],
                "CreateTime": "",
                "Dataset": {
                    "DatasetMetricsId": "",
                    "FileRelativePaths": [],
                    "Id": "gsm8k",
                    "InferParam": "",
                    "InferredForModels": [],
                    "JudgingFrameworkEnvs": [],
                    "MetricNames": [
                        "Accuracy"
                    ],
                    "Name": "",
                    "Path": "",
                    "Type": "BUILT_IN_OBJDS"
                },
                "Description": "小学数学题数据集，测试基础数学推理能力",
                "EvaluationSetId": "gsm8k",
                "KeywordList": [
                    "数学"
                ],
                "Mode": "INFER_EVALUATE",
                "Name": "GSM8K",
                "Source": "BUILT_IN",
                "UpdateTime": ""
            }
        ],
        "TotalCount": 0,
        "RequestId": "6b959c50-d690-41b6-8e56-cddb2a37b1e4"
    }
}
```

