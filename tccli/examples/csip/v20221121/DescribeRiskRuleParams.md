**Example 1: 查询风险规则自定义阈值表单及所选账号的当前配置**



Input: 

```
tccli csip DescribeRiskRuleParams --cli-unfold-argument  \
    --RuleID tc_155 \
    --UserAppIDs 251009111
```

Output: 
```
{
    "Response": {
        "AccountParams": [
            {
                "AppID": 251009111,
                "InvalidKeys": [],
                "IsCustomized": true,
                "Params": "{\"business_ports\":[\"80\",\"22\"]}",
                "UpdateTime": "2026-11-20 14:08:43"
            }
        ],
        "Fields": [
            {
                "DefaultValue": "[\"80\", \"443\", \"8080\"]",
                "Description": "允许对全部网段开放的业务端口，支持单端口或端口段，如 80、8000-8100（不支持 ALL）；默认 80、443、8080",
                "InputType": "input",
                "Key": "business_ports",
                "Label": "业务端口",
                "MaxItems": 50,
                "MinItems": 1,
                "Rule": "port_range",
                "SelectOption": [],
                "Type": "string_list"
            }
        ],
        "RuleID": "tc_155",
        "RuleName": "安全组存在放通非业务端口全部网段的规则",
        "RequestId": "21684b9d-3047-4164-9cac-afe55a897c3d"
    }
}
```

