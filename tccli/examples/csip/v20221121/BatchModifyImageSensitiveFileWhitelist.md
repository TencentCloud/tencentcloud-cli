**Example 1: 批量修改容器镜像敏感文件白名单**



Input: 

```
tccli csip BatchModifyImageSensitiveFileWhitelist --cli-unfold-argument  \
    --RuleId 2 \
    --MemberId mem-12e1se11 \
    --Status 1
```

Output: 
```
{
    "Response": {
        "RequestId": "33b30c4c-b6b9-4c90-9307-d993fc04ac8c"
    }
}
```

