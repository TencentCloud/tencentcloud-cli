**Example 1: 创建镜像关联超级节点导出任务**



Input: 

```
tccli csip CreateImageAssociatedSuperNodeListExportJob --cli-unfold-argument  \
    --MemberId mem-12e1se11 \
    --Id 1 \
    --Save 1 \
    --ExportName super_node_export_save
```

Output: 
```
{
    "Response": {
        "JobID": "7fdde599-5823-4d73-9b90-54c70a21f912",
        "RequestId": "d3172e7a-64a9-46f8-b6b7-095abc944589"
    }
}
```

