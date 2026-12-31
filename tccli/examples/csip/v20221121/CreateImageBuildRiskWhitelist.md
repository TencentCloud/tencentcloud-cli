**Example 1: 创建容器镜像构建指令风险白名单**



Input: 

```
tccli csip CreateImageBuildRiskWhitelist --cli-unfold-argument  \
    --MemberId mem-12e1se11 \
    --BuildRuleIds 1
```

Output: 
```
{
    "Response": {
        "RequestId": "928fc81c-de63-43c0-a635-e813f6e54392"
    }
}
```

