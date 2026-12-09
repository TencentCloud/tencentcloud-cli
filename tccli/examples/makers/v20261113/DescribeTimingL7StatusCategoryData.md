**Example 1: 查询 L7 状态码分类时序数据**



Input: 

```
tccli makers DescribeTimingL7StatusCategoryData --cli-unfold-argument  \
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
                "Legend": "1XX",
                "Type": "1XX",
                "TypeValue": [
                    {
                        "Avg": 0,
                        "Detail": [],
                        "Max": 0,
                        "MetricName": "l7Flow_request",
                        "Sum": 0
                    }
                ]
            }
        ],
        "RequestId": "22cf94e0-f593-4f9b-b13d-5f4ac25e06dc"
    }
}
```

