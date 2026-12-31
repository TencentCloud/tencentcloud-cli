**Example 1: 查询集团成员列表**



Input: 

```
tccli fwm DescribeOrganMembers --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "Members": [
            {
                "AccountGroup": null,
                "AppId": "1302477603",
                "CfwCapable": 0,
                "CfwInstanceId": "",
                "CfwManaged": 1,
                "CfwPayStatus": 0,
                "CfwShareRole": "none",
                "CfwShareRoleDisplay": "none",
                "CfwSharerAppId": "",
                "CfwSharerMemberId": "",
                "IsCfwPostPay": 0,
                "JoinType": "Create",
                "MemberCreateTime": "2026-04-07 11:50:55",
                "MemberId": "mem-tencent-47b8063dcacdf755",
                "Nickname": "映射计费测试账号1302477603",
                "NodeName": "Root",
                "PolicyAnalysisEnabled": 0,
                "Role": "delegatedAdmin",
                "RoleDisplay": "delegatedAdmin",
                "SgFreeClaimed": 1,
                "SgManaged": 0,
                "SubAccountCount": 0,
                "Uin": "100014712605",
                "WafPayStatus": 0,
                "WafShareRole": "none",
                "WafShareTaskPending": 0
            }
        ],
        "TotalCount": 8,
        "WafSharerCandidates": [
            {
                "AppId": "260104534",
                "MemberId": "mem-tencent-ba58871492594704",
                "Nickname": "josephtest",
                "NodeName": "test_part",
                "Uin": "700002536529"
            }
        ],
        "RequestId": "a893c9b5-c7e8-4a4a-a203-128cc147bc5c"
    }
}
```

**Example 2: 根据成员Id查询集团成员信息**



Input: 

```
tccli fwm DescribeOrganMembers --cli-unfold-argument  \
    --Filters.0.Name MemberId \
    --Filters.0.Values mem-tencent-47b8063dcacdf755 \
    --Filters.0.OperatorType 1
```

Output: 
```
{
    "Response": {
        "Members": [
            {
                "AccountGroup": null,
                "AppId": "1302477603",
                "CfwCapable": 0,
                "CfwInstanceId": "",
                "CfwManaged": 1,
                "CfwPayStatus": 0,
                "CfwShareRole": "none",
                "CfwShareRoleDisplay": "none",
                "CfwSharerAppId": "",
                "CfwSharerMemberId": "",
                "IsCfwPostPay": 0,
                "JoinType": "Create",
                "MemberCreateTime": "2026-04-07 11:50:55",
                "MemberId": "mem-tencent-47b8063dcacdf755",
                "Nickname": "映射计费测试账号1302477603",
                "NodeName": "Root",
                "PolicyAnalysisEnabled": 0,
                "Role": "delegatedAdmin",
                "RoleDisplay": "delegatedAdmin",
                "SgFreeClaimed": 1,
                "SgManaged": 0,
                "SubAccountCount": 0,
                "Uin": "100014712605",
                "WafPayStatus": 0,
                "WafShareRole": "none",
                "WafShareTaskPending": 0
            }
        ],
        "TotalCount": 1,
        "WafSharerCandidates": [
            {
                "AppId": "260104534",
                "MemberId": "mem-tencent-ba58871492594704",
                "Nickname": "josephtest",
                "NodeName": "test_part",
                "Uin": "700002536529"
            }
        ],
        "RequestId": "d1b6489c-c661-4b47-8212-a6c90aee5052"
    }
}
```

