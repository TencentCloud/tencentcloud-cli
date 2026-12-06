**Example 1: 查询页面不存在的事件总数**

单项查询页面不存在的事件数。此示例中计数为 0，MaybeUncollected 为 true，表示该子类型可能尚未接入采集。

Input: 

```
tccli rum DescribeTDEMMetricSummary --cli-unfold-argument  \
    --AppId 14 \
    --StartTime 1796224200000 \
    --EndTime 1796224201000 \
    --EventType js_error \
    --SubType page_not_found \
    --Metrics count
```

Output: 
```
{
    "Response": {
        "MaybeUncollected": true,
        "Metrics": [
            {
                "Name": "Count",
                "Value": 0
            }
        ],
        "RequestId": "eedfb573-69b3-4238-b627-6a234748a8b2"
    }
}
```

