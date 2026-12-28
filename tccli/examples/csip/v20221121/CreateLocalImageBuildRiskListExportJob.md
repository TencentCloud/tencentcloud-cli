**Example 1: 创建本地镜像构建指令风险列表导出任务**



Input: 

```
tccli csip CreateLocalImageBuildRiskListExportJob --cli-unfold-argument  \
    --Filter.Filters.0.Name RuleName \
    --Filter.Filters.0.OperatorType 9 \
    --Filter.Filters.0.Values 代码应避免硬编码密码和密钥 \
    --Filter.Limit 5000000 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-6f5795752f66e429 \
    --Save 1
```

Output: 
```
{
    "Response": {
        "JobID": "f025e6a1-f36d-48f3-afbf-41f2af4e8523",
        "RequestId": "ed459cab-4db6-4ad7-8a50-14371a92d737"
    }
}
```

