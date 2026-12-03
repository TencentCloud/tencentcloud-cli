**Example 1: 修改模型性能评测整体结论**



Input: 

```
tccli tione ModifyPerformanceEvaluationConclusionConfig --cli-unfold-argument  \
    --TiProjectId 0 \
    --TaskId eval-pc11e3odn0tj4 \
    --ModelMetricConclusionConfigList.0.ModelName test-deep \
    --ModelMetricConclusionConfigList.0.ModelPerfConfigList.0.ConfigName test-cos-多并发 \
    --ModelMetricConclusionConfigList.0.ModelPerfConfigList.0.MetricConcurrencyConfigList.0.Name Avg TTFT \
    --ModelMetricConclusionConfigList.0.ModelPerfConfigList.0.MetricConcurrencyConfigList.0.Concurrency 1
```

Output: 
```
{
    "Response": {
        "RequestId": "dcdf43a3-65d9-47ca-80cb-bc6eabe44a2b"
    }
}
```

