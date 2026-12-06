**Example 1: 查询页面不存在的事件趋势**

按 5 分钟粒度查询页面不存在的事件趋势。此示例中 MaybeUncollected 为 true，表示该子类型可能尚未接入采集。

Input: 

```
tccli rum DescribeTDEMMetricTrend --cli-unfold-argument  \
    --AppId 14 \
    --StartTime 1796224200000 \
    --EndTime 1796224201000 \
    --Granularity 5m \
    --EventType js_error \
    --SubType page_not_found \
    --Metrics count
```

Output: 
```
{
    "Response": {
        "Granularity": "5m",
        "MaybeUncollected": true,
        "RequestId": "604782d1-4f35-4946-89f9-a5fa41ff822e"
    }
}
```

