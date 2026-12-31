**Example 1: 修改本地镜像木马白名单**



Input: 

```
tccli csip ModifyLocalImageVirusWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-0d116f33cfd9e503 \
    --RuleId 55 \
    --Status 1
```

Output: 
```
{
    "Response": {
        "RequestId": "fcce8d8a-7da6-4510-9ef8-67855626f247"
    }
}
```

