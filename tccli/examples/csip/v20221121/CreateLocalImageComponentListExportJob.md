**Example 1: 创建本地镜像组件列表导出任务**



Input: 

```
tccli csip CreateLocalImageComponentListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name Type \
    --Filter.Filters.0.OperatorType 7 \
    --Filter.Filters.0.Values APP_COMPONENT \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --Id 2560 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "JobID": "b1d8371b-8c82-49e4-bf13-ebb493aec266",
        "RequestId": "b76be56b-90ee-47b3-97f4-c43916232785"
    }
}
```

