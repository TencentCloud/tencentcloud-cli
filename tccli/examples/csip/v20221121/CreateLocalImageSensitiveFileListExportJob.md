**Example 1: 创建本地镜像敏感文件列表导出任务**



Input: 

```
tccli csip CreateLocalImageSensitiveFileListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name FileName \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values credentials \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-6f5795752f66e429 \
    --Save 1
```

Output: 
```
{
    "Response": {
        "JobID": "840d2d9c-1b4d-4299-a112-5b8a635d5d9c",
        "RequestId": "08b0a828-1662-4f17-b974-177b4db83410"
    }
}
```

