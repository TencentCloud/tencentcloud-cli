**Example 1: 查询模板列表**



Input: 

```
tccli fwm DescribeAclTemplates --cli-unfold-argument  \
    --Filters.0.Name Scope \
    --Filters.0.Values 2 \
    --Filters.0.OperatorType 1 \
    --Order asc \
    --By UpdateTime
```

Output: 
```
{
    "Response": {
        "AclTemplates": [
            {
                "CreateTime": "2026-07-24 15:42:07",
                "IpVersion": 0,
                "ItemCount": 1,
                "ProtocolType": "",
                "RelatedRuleGroups": [],
                "RelatedRules": [],
                "Replicas": [
                    {
                        "CfwTmplId": "",
                        "CfwUuid": "ipm-mpmm95ve",
                        "Member": {
                            "AppId": "1300448058",
                            "MemberId": "mem-tencent-e4f32cfd87465a17",
                            "Nickname": "天空之蓝",
                            "NodeName": "",
                            "Uin": "100011616646"
                        }
                    }
                ],
                "Scope": 2,
                "TemplateContent": "10.0.0.1",
                "TemplateDesc": "vpc-one",
                "TemplateId": "fwmipt-zg9phedegs",
                "TemplateName": "vpc-one",
                "TemplateType": 1,
                "UpdateTime": "2026-07-24 15:42:07"
            }
        ],
        "DomainTemplateCount": 0,
        "IpTemplateCount": 2,
        "NameList": [
            "vpc-one"
        ],
        "PortTemplateCount": 0,
        "TotalCount": 2,
        "RequestId": "0027d0c3-bb8f-4e10-81d5-07ae22781996"
    }
}
```

