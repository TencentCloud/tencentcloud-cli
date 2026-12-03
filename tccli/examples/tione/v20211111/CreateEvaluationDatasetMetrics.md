**Example 1: 更新评测的数据集指标配置**

更新已有的数据集-指标配置

Input: 

```
tccli tione CreateEvaluationDatasetMetrics --cli-unfold-argument  \
    --DatasetMetricsId eval-d1
```

Output: 
```
{
    "Response": {
        "DatasetMetricsId": "eval-d2",
        "RequestId": "foo"
    }
}
```

