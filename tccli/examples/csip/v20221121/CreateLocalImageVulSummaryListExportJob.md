**Example 1: 创建本地镜像漏洞概览列表导出任务**



Input: 

```
tccli csip CreateLocalImageVulSummaryListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name VulName \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values 'zlib 安全漏洞 (CVE-2022-37434)' \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "JobID": "f30da5b0-6f4f-4789-803f-ccc250d3cdbe",
        "RequestId": "aad47e32-b162-4590-a9ed-7dcc98a99eea"
    }
}
```

