**Example 1: 修改本地镜像漏洞白名单**



Input: 

```
tccli csip ModifyLocalImageVulWhitelist --cli-unfold-argument  \
    --MemberId mem-aws-60591177eb3c87cb \
    --RuleId 345 \
    --Status 1
```

Output: 
```
{
    "Response": {
        "RequestId": "4ba1c36c-d4bb-4268-8846-3bb347d44097"
    }
}
```

