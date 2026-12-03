**Example 1: ModifyEvaluationTemplate**



Input: 

```
tccli tione ModifyEvaluationTemplate --cli-unfold-argument  \
    --EvaluationTemplate.EvaluationTemplateId ******************* \
    --EvaluationTemplate.Category EFFICIENCY \
    --EvaluationTemplate.Name ******** \
    --EvaluationTemplate.AdministratorList.0.SubUin ************ \
    --EvaluationTemplate.AdministratorList.0.SubUinName ********* \
    --EvaluationTemplate.Description  \
    --EvaluationTemplate.Repetition 1 \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.Name 短文本1k \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.Mode CONCURRENCY_TEST \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.TestMethod BY_DURATION \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.Concurrency 1 \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.InputTokenNumber 2000 \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.OutputTokenNumber 2000 \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.RequestNumber 5 \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupDurationInSeconds 300 \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupConcurrency 4 \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupDataset.Source INPUT \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupDataset.Dataset.Type CFS \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupDataset.Dataset.Id cfs-3vrxmpwb \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupDataset.Dataset.Path /data/warmup/short-text.jsonl \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.SendingStrategy WAITING \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.ObservedMetrics 'TTFT 平均值' \
    --EvaluationTemplate.PerformanceEvaluationConfigList.0.DatasetSource RANDOM
```

Output: 
```
{
    "Response": {
        "EvaluationTemplateId": "*******************",
        "RequestId": "requestid"
    }
}
```

