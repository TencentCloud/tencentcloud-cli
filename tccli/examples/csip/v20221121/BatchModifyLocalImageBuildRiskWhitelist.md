**Example 1: 批量修改本地镜像构建指令风险白名单**



Input: 

```
tccli csip BatchModifyLocalImageBuildRiskWhitelist --cli-unfold-argument  \
    --MemberId mem-tencent-54213b157ddf7170 \
    --RuleId 53 \
    --Status 0
```

Output: 
```
{
    "Response": {
        "RequestId": "cad74432-e1e9-4afb-b9ba-1226b3d288ca"
    }
}
```

