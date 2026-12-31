**Example 1: 修改风险规则自定义阈值**



Input: 

```
tccli csip ModifyRiskRuleParams --cli-unfold-argument  \
    --Params {"business_ports":["80","22"]} \
    --RuleID tc_155
```

Output: 
```
{
    "Response": {
        "Message": "Success",
        "RequestId": "4f0397c4-401f-4ca9-a324-01f7008276d4"
    }
}
```

