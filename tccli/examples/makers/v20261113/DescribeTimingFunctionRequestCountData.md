**Example 1: 查询边缘函数执行次数分类时序数据**



Input: 

```
tccli makers DescribeTimingFunctionRequestCountData --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --StartTime 2026-12-08T15:00:00+08:00 \
    --EndTime 2026-12-09T15:00:00+08:00 \
    --Interval hour \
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
                "Legend": "总请求数",
                "Type": "total",
                "TypeValue": [
                    {
                        "Avg": 0,
                        "Detail": [],
                        "Max": 0,
                        "MetricName": "function_requestCount",
                        "Sum": 0
                    }
                ]
            }
        ],
        "RequestId": "309beb51-0e55-4d30-82ad-7a6aed8f099b"
    }
}
```

