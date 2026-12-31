**Example 1: 查询本地镜像定时扫描任务预览**



Input: 

```
tccli csip DescribeLocalImageTimedScanTaskPreview --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --TargetType EXCLUDE_CONFIG \
    --TaskId 990346
```

Output: 
```
{
    "Response": {
        "Images": [],
        "PreviewUpdatedAt": "2026-11-27T14:40:10+08:00",
        "TotalCount": 0,
        "RequestId": "a90fdf92-1de3-4972-9c79-19b34a9de559"
    }
}
```

