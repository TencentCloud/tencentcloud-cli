**Example 1: 创建镜像敏感文件列表导出任务**



Input: 

```
tccli csip CreateImageSensitiveFileListExportJob --cli-unfold-argument  \
    --MemberId mem-12e1se11 \
    --Save 1 \
    --ExportName sensitive*****_export
```

Output: 
```
{
    "Response": {
        "JobID": "ed7fb30f-f4a3-4924-ad67-5c2eaaea0a57",
        "RequestId": "29c692e7-0bee-4b7a-831d-95f191ba9fea"
    }
}
```

