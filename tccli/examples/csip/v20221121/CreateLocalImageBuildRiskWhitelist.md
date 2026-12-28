**Example 1: 创建本地镜像构建指令风险白名单**



Input: 

```
tccli csip CreateLocalImageBuildRiskWhitelist --cli-unfold-argument  \
    --BuildRuleIds 26 \
    --MemberId mem-tencent-54213b157ddf7170 \
    --Remark  \
    --Scope 1 \
    --Status 1
```

Output: 
```
{
    "Response": {
        "RequestId": "9480f5df-4b79-43a0-9229-fd245bc7597c"
    }
}
```

