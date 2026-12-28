**Example 1: 创建镜像构建指令风险列表导出任务**



Input: 

```
tccli csip CreateImageBuildRiskListExportJob --cli-unfold-argument  \
    --Save 1 \
    --ExportName build_risk_export
```

Output: 
```
{
    "Response": {
        "JobID": "2750d046-22a0-427b-968f-4acd6c4cf5a4",
        "RequestId": "d6ffa645-19f9-4611-ab7e-7e439120e0b1"
    }
}
```

