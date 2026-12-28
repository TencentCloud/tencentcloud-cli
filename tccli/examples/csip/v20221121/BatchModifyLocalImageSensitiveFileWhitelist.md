**Example 1: 批量修改本地镜像敏感文件白名单**



Input: 

```
tccli csip BatchModifyLocalImageSensitiveFileWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-1eea1069187aa5a6 \
    --RuleId 63 \
    --Status 1
```

Output: 
```
{
    "Response": {
        "RequestId": "7714cd68-ff07-495e-825f-c647baa0b7d7"
    }
}
```

