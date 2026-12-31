**Example 1: 查询镜像敏感文件分类列表**



Input: 

```
tccli csip DescribeImageSensitiveFileCategoryList --cli-unfold-argument  \
    --MemberId mem-12e1se11
```

Output: 
```
{
    "Response": {
        "List": [
            {
                "Category": "凭据",
                "CategoryEn": "Credential"
            }
        ],
        "RequestId": "f2e36e6f-7e04-4aea-8e13-e254f049357e"
    }
}
```

