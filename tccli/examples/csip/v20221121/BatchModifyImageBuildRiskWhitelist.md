**Example 1: 批量修改容器镜像构建指令风险白名单**



Input: 

```
tccli csip BatchModifyImageBuildRiskWhitelist --cli-unfold-argument  \
    --RuleId 1 \
    --MemberId mem-12e1se11 \
    --Status 0
```

Output: 
```
{
    "Response": {
        "RequestId": "31bb6a28-c2a6-4fd2-9c48-2562d581e711"
    }
}
```

