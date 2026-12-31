**Example 1: 删除本地镜像漏洞白名单**



Input: 

```
tccli csip DeleteLocalImageVulWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-27051d6e361ec69a \
    --RuleId 340
```

Output: 
```
{
    "Response": {
        "RequestId": "653ef647-6aed-436d-a0c4-d68c050e0088"
    }
}
```

