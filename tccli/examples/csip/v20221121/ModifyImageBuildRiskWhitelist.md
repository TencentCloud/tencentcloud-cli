**Example 1: 修改容器镜像构建指令风险白名单**



Input: 

```
tccli csip ModifyImageBuildRiskWhitelist --cli-unfold-argument  \
    --RuleId 1 \
    --MemberId mem-12e1se11 \
    --Scope 1 \
    --Remark 白名单remark \
    --Status 1 \
    --Name 测试白名单
```

Output: 
```
{
    "Response": {
        "RequestId": "53c24bd8-a3b3-495d-9a38-e720d47a66d5"
    }
}
```

