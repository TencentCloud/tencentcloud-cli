**Example 1: 创建性能评测**



Input: 

```
tccli tione CreatePerformanceEvaluation --cli-unfold-argument  \
    --TiProjectId 0 \
    --PerformanceEvaluation.Name perf-test-llama32-1b \
    --PerformanceEvaluation.Models.0.InferParam {"temperature":0.7,"top_p":0.9,"max_tokens":1024,"repetition_penalty":1.05} \
    --PerformanceEvaluation.Models.0.SystemPrompt You are a helpful assistant. \
    --PerformanceEvaluation.Models.0.Name llama3.2-1b-chat \
    --PerformanceEvaluation.Models.0.ThirdPartyAPIInfo.URL http://ms-47hn7nxv-100030513581.gw.ap-shanghai.test.ti.tencentcs.com/ms-47hn7nxv \
    --PerformanceEvaluation.Models.0.ThirdPartyAPIInfo.AuthorizationHTTPHeader.Key Authorization \
    --PerformanceEvaluation.Models.0.ThirdPartyAPIInfo.AuthorizationHTTPHeader.Value 3f8a9d5421873d5 \
    --PerformanceEvaluation.Models.0.ThirdPartyAPIInfo.PathSuffix /v1/chat/completions \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.Name short-text \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.Mode CONCURRENCY_TEST \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.TestMethod BY_DURATION \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.Concurrency 1 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.ContextLength 4096 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.InputTokenNumber 1024 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.OutputTokenNumber 1024 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.DurationInSeconds 120 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupDurationInSeconds 30 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupConcurrency 2 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.WarmupConfig.WarmupDataset.Source RANDOM \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.StoppingCondition.MaxDurationInSeconds 600 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.StoppingCondition.MaxFailureRate 0.1 \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ConcurrencyTestConfig.SendingStrategy CONTINUOUS \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.ObservedMetrics 'TTFT 平均值' \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.EvaluationSet.Mode PERFORMANCE_EVALUATION \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.EvaluationSet.Name perf-short-text \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.EvaluationSet.Dataset.Type CFS \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.EvaluationSet.Dataset.Id cfs-3vrxmpwb \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.EvaluationSet.Dataset.Path /perf/short-text \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.EvaluationSet.Category EFFICIENCY \
    --PerformanceEvaluation.PerformanceEvaluationConfigList.0.DatasetSource RANDOM \
    --PerformanceEvaluation.JobResource.ChargeType PREPAID \
    --PerformanceEvaluation.JobResource.ResourceGroupId rsg-d5nm2chp \
    --PerformanceEvaluation.JobResource.ResourceGroupName kyanli \
    --PerformanceEvaluation.JobResource.Resources.Cpu 4000 \
    --PerformanceEvaluation.JobResource.Resources.Memory 10240 \
    --PerformanceEvaluation.JobResource.Resources.Gpu 0 \
    --PerformanceEvaluation.JobResource.Resources.GpuType  \
    --PerformanceEvaluation.JobResource.Resources.RealGpu 0 \
    --PerformanceEvaluation.JobResource.Resources.EnableRDMA False \
    --PerformanceEvaluation.JobResource.InstanceType  \
    --PerformanceEvaluation.JobResource.InstanceTypeAlias  \
    --PerformanceEvaluation.JobResource.InstancePerReplicas 0 \
    --PerformanceEvaluation.JobResource.DeployType  \
    --PerformanceEvaluation.JobResource.ResourceGroupSWType SW \
    --PerformanceEvaluation.Mode PLAIN
```

Output: 
```
{
    "Response": {
        "TaskId": "eval-pc22hjwg6nn9c",
        "RequestId": "requestid"
    }
}
```

