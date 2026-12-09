**Example 1: 查询边缘函数时序分析数据**



Input: 

```
tccli makers DescribeTimingFunctionAnalysisData --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --StartTime 2026-12-08T15:00:00+08:00 \
    --EndTime 2026-12-09T15:00:00+08:00 \
    --Interval hour \
    --MetricNames function_cpuCostTime \
    --Area global \
    --ProjectId makers-******vmdfmg \
    --Env Production \
    --Hosts makers-ji9e**********dgeone.app
```

Output: 
```
{
    "Response": {
        "Data": [
            {
                "TypeValue": [
                    {
                        "Avg": 0,
                        "Detail": [],
                        "Max": 0,
                        "MetricName": "function_cpuCostTime",
                        "Sum": 0
                    }
                ]
            }
        ],
        "RequestId": "29750281-87e0-493e-bbad-8e7d1b026067"
    }
}
```

