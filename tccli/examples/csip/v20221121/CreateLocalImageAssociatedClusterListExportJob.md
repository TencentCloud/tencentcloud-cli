**Example 1: 创建本地镜像关联集群信息导出任务**



Input: 

```
tccli csip CreateLocalImageAssociatedClusterListExportJob --cli-unfold-argument  \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --Id 2578 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "JobID": "cfaf84f2-d1f0-407a-b735-810510f97c8b",
        "RequestId": "2bfed316-0de9-4e33-85c7-686e5b6d5da5"
    }
}
```

