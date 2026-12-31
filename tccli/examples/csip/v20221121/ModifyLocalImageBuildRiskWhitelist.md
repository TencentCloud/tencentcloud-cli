**Example 1: 修改本地镜像构建指令风险白名单**



Input: 

```
tccli csip ModifyLocalImageBuildRiskWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-4370aa5d04113461 \
    --RuleId 55 \
    --Status 0
```

Output: 
```
{
    "Response": {
        "RequestId": "5f18eafe-1fd2-4124-837e-5090523b4c9c"
    }
}
```

