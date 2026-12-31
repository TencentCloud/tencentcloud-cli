**Example 1: 查询镜像敏感文件列表**



Input: 

```
tccli csip DescribeImageSensitiveFileList --cli-unfold-argument  \
    --MemberId mem-12e1se11 \
    --Filter.Filters.0.Name LayerId \
    --Filter.Filters.0.Values sha256:86244a7a02573d8287b99ea532c533441a86d3f5454199850ceee4fbf62a8bb1
```

Output: 
```
{
    "Response": {
        "SensitiveFileList": [],
        "TotalCount": 0,
        "RequestId": "15d68c3a-f5f4-40d7-8adf-416268ca1fbe"
    }
}
```

