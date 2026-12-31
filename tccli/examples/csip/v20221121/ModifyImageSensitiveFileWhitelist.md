**Example 1: 修改容器镜像敏感文件白名单**



Input: 

```
tccli csip ModifyImageSensitiveFileWhitelist --cli-unfold-argument  \
    --RuleId 1 \
    --MemberId mem-12e1se11 \
    --Remark 测试** \
    --Status 1 \
    --Name 测试**
```

Output: 
```
{
    "Response": {
        "RequestId": "e67b9638-d2e7-4225-ae11-c810cab44976"
    }
}
```

