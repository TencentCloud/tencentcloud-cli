**Example 1: 获取性能评测整体结果**



Input: 

```
tccli tione DescribePerformanceEvaluationMetrics --cli-unfold-argument  \
    --TiProjectId 0 \
    --TaskId eval-pc11e3odn0tj4
```

Output: 
```
{
    "Response": {
        "ModelMetricConclusionConfigList": [
            {
                "ModelName": "test-deep",
                "ModelPerfConfigList": [
                    {
                        "ConfigName": "test-cos-多并发",
                        "MetricConcurrencyConfigList": [
                            {
                                "Concurrency": 1,
                                "Name": "Avg TTFT"
                            }
                        ]
                    }
                ]
            }
        ],
        "ModelMetrics": [
            {
                "ConfigMetrics": [
                    {
                        "ConfigName": "test-cos-多并发",
                        "DurationInSeconds": 22,
                        "FailureCode": "",
                        "FailureReason": "",
                        "Mode": "CONCURRENCY_TEST",
                        "StageMetrics": [
                            {
                                "Concurrency": 1,
                                "EndTime": "2026-05-13T16:03:47.389+08:00",
                                "Load": 0,
                                "Metrics": [
                                    {
                                        "IsInvalid": false,
                                        "Name": "Avg TTFT",
                                        "Unit": "s",
                                        "Value": 0.0418
                                    }
                                ],
                                "StageIndex": 0,
                                "StartTime": "2026-05-13T16:03:35.261+08:00",
                                "Status": "COMPLETED",
                                "TimeSeriesMetrics": [
                                    {
                                        "ElapsedSeconds": 0,
                                        "Metrics": [
                                            {
                                                "IsInvalid": false,
                                                "Name": "Total Requests",
                                                "Unit": "",
                                                "Value": 11
                                            }
                                        ],
                                        "Timestamp": ""
                                    }
                                ]
                            }
                        ],
                        "Status": "COMPLETED"
                    }
                ],
                "ModelName": "test-deep"
            }
        ],
        "RequestId": "42d5ad3e-2dcb-4bc7-9848-db1d68a4a349"
    }
}
```

