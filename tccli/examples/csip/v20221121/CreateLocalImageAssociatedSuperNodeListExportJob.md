**Example 1: 创建本地镜像关联超级节点导出任务**



Input: 

```
tccli csip CreateLocalImageAssociatedSuperNodeListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name NodeId \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values eklet-subnet-8jlooniu-63kpht5v \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --Id 2561 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "JobID": "01a77f7d-d17a-42b0-a06f-d9cb4493a5f2",
        "RequestId": "1868ecaa-af67-453e-ab7d-d98786930231"
    }
}
```

