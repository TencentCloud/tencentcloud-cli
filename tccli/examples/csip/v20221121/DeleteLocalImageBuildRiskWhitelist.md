**Example 1: 删除本地镜像构建指令风险白名单**



Input: 

```
tccli csip DeleteLocalImageBuildRiskWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-0e09e9a8aa88b35a \
    --RuleId 52
```

Output: 
```
{
    "Response": {
        "RequestId": "6ff1235d-a568-404f-a792-85ed9b319f8d"
    }
}
```

