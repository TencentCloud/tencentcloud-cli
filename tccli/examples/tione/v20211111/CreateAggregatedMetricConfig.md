**Example 1: 创建聚合指标配置**



Input: 

```
tccli tione CreateAggregatedMetricConfig --cli-unfold-argument  \
    --AggregatedMetricConfig.Name 1930 \
    --AggregatedMetricConfig.AggregatedMetrics.0.Name klklkl \
    --AggregatedMetricConfig.AggregatedMetrics.0.Method AVERAGE \
    --AggregatedMetricConfig.AggregatedMetrics.0.DetailedMetrics.0.DatasetName custom \
    --AggregatedMetricConfig.AggregatedMetrics.0.DetailedMetrics.0.MetricNames diy
```

Output: 
```
{
    "Response": {
        "AggregatedMetricConfigId": "eval-garpivyyw0n7k",
        "RequestId": "foo"
    }
}
```

