**Example 1: 查询站点 L7 访问时序数据**



Input: 

```
tccli makers DescribeZoneL7AnalysisData --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --StartTime 2026-12-08T15:00:00+08:00 \
    --EndTime 2026-12-09T15:00:00+08:00 \
    --Interval hour \
    --MetricNames l7Flow_flux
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
                        "MetricName": "l7Flow_flux",
                        "Sum": 0
                    }
                ]
            }
        ],
        "RequestId": "d7b8ea37-8c7e-428a-a2b4-f6241ece7afc"
    }
}
```

