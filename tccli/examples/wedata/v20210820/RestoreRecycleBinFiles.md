**Example 1: 批量恢复回收站中文件示例**



Input: 

```
tccli wedata RestoreRecycleBinFiles --cli-unfold-argument  \
    --ProjectId 1460947878944567296 \
    --RecycleFiles.0.ItemId 48fd8809-a974-4013-844f-66a86e93bf4d \
    --RecycleFiles.0.ItemName ffffff.ipynb \
    --RecycleFiles.0.ItemType notebook \
    --RecycleFiles.0.SourceType code_studio \
    --RecycleFiles.0.AccessScope SHARED \
    --RecycleFiles.0.ParentFolderId  \
    --RecycleFiles.0.TrashPath /ffffff.ipynb
```

Output: 
```
{
    "Response": {
        "Error": {
            "Code": "InvalidParameter",
            "Message": "参数验证失败:回收站中文件不存在或已被删除"
        },
        "RequestId": "8432f01c-e7b7-4ae3-94a2-def7cbe21e29"
    }
}
```

