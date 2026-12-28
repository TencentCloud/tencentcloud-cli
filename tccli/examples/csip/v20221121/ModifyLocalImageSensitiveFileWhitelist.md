**Example 1: 修改本地镜像敏感文件白名单**



Input: 

```
tccli csip ModifyLocalImageSensitiveFileWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-1eea1069187aa5a6 \
    --RuleId 63 \
    --Status 0
```

Output: 
```
{
    "Response": {
        "RequestId": "ca250d63-8289-4210-8288-f1a7cebe0f21"
    }
}
```

