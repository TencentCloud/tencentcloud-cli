**Example 1: 查询 Blob 请求流量与存储容量时序统计**



Input: 

```
tccli makers DescribeBlobStats --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --Granularity 1hour \
    --StartTime 2026-12-08 07:00:00 \
    --EndTime 2026-12-09 07:00:00 \
    --ProjectId makers-******cwvens \
    --TimezoneOffset 480
```

Output: 
```
{
    "Response": {
        "Storage": [
            {
                "ObjectCount": 210,
                "SnapshotTime": "2026-12-08 07:00:00",
                "TotalSizeBytes": 5209325619
            }
        ],
        "TimeSeries": [],
        "RequestId": "0a9ccc97-9839-4b71-8f32-3689a72c30da"
    }
}
```

