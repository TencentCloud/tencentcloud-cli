**Example 1: 批量修改本地镜像漏洞白名单**



Input: 

```
tccli csip BatchModifyLocalImageVulWhitelist --cli-unfold-argument  \
    --RuleId 364 \
    --Status 0
```

Output: 
```
{
    "Response": {
        "RequestId": "bb931d19-9bfd-423a-a004-6d0303fb244a"
    }
}
```

