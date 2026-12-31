**Example 1: 调用示例**



Input: 

```
tccli csip DescribeAIAgentHostList --cli-unfold-argument  \
    --Filter.Limit 10 \
    --Filter.Offset 0
```

Output: 
```
{
    "Response": {
        "HostList": [
            {
                "UUID": "e10adc39-9ba3-4b2a-8f6c-0a1b2c3d4e5f",
                "InstanceID": "ins-7xdsd8tg",
                "InstanceName": "web-server-01",
                "AgentList": [
                    {
                        "AgentName": "********",
                        "AgentModel": [
                            "***********"
                        ],
                        "IdentityTimeFirst": "2026-05-12T16:49:59Z"
                    },
                    {
                        "AgentName": "**********",
                        "AgentModel": [
                            "***************"
                        ],
                        "IdentityTimeFirst": "2026-05-15T09:30:00Z"
                    }
                ],
                "MetadataRiskList": [
                    "AK_TMP"
                ],
                "IdentityTimeFirst": "2026-05-12T16:49:59Z",
                "IdentityTimeLast": "2026-05-20T10:00:00Z",
                "IdentityMethod": "ASSET",
                "SandboxStat": {
                    "TrafficPluginInstallStatus": "INSTALLED",
                    "TrafficPluginActivityTime": "2026-11-10T08:00:00Z",
                    "TrafficPluginStatus": "SUCCESS",
                    "TrafficPluginMessage": "安装成功",
                    "CommandPluginInstallStatus": "INSTALLED",
                    "AutoHookEnable": false,
                    "ModuleStat": [
                        {
                            "Name": "ACL",
                            "Status": "ON",
                            "RuleCount": 2,
                            "AlertCount": 1
                        },
                        {
                            "Name": "DLP",
                            "Status": "OFF",
                            "RuleCount": 0,
                            "AlertCount": 0
                        },
                        {
                            "Name": "LLM_AUDIT",
                            "Status": "ON",
                            "RuleCount": 1,
                            "AlertCount": 0
                        }
                    ]
                },
                "SkillStat": {
                    "AlertCount": 1
                },
                "PayStatus": "PRO",
                "MachineInfo": {
                    "MachineType": "CVM",
                    "WanIP": "203.0.113.10",
                    "PrivateIP": "10.0.0.12",
                    "TagItems": [
                        {
                            "ID": 1,
                            "TagKey": "prod-web",
                            "TagKeyEn": "prod-web",
                            "TagValue": "线上",
                            "TagValueEn": "online",
                            "Description": "",
                            "Color": "blue"
                        }
                    ],
                    "Quuid": "5a3f2b8c-1d4e-4f6a-9b2c-0d8e7f6a5b4c",
                    "RegionId": 1
                }
            }
        ],
        "TotalCount": 5,
        "RequestId": "9d9a9182-3c03-4e36-9fcf-3021a3af27ba"
    }
}
```

