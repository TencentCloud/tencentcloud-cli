**Example 1: 批量修改本地镜像木马白名单**



Input: 

```
tccli csip BatchModifyLocalImageVirusWhitelist --cli-unfold-argument  \
    --RuleId 54 \
    --Status 1
```

Output: 
```
{
    "Response": {
        "RequestId": "bf497665-8962-4fc7-af55-894756d9b3a3"
    }
}
```

