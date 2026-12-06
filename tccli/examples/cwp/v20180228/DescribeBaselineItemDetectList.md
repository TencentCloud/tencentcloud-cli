**Example 1: 全部检测项视角结果**



Input: 

```
tccli cwp DescribeBaselineItemDetectList --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "List": [
            {
                "ItemId": 2162,
                "ItemName": "确保配置/etc/shadow的权限",
                "ItemDesc": "***********文件用于存储有关用户账户的信息，这些信息对于这些账户的安全性至关重要，例如哈希密码和其他安全信息。",
                "FixMethod": "运行以下命令以设置***********************************************************************",
                "RuleId": 13,
                "RuleName": "国际标准-CentOS 7安全基线检查Level1",
                "HostCount": 1,
                "FirstTime": "2022-07-18 13:33:12",
                "LastTime": "2022-07-21 21:25:01",
                "DetectStatus": 3,
                "Level": 2,
                "DetectResult": "result***",
                "PassedHostCount": 1,
                "NotPassedHostCount": 0
            },
            {
                "ItemId": 2189,
                "ItemName": "确保未启用HTTP服务",
                "ItemDesc": "HTTP或Web服务器提供托管网站内容的功能。",
                "FixMethod": "运行以下命令以禁用*************************************",
                "RuleId": 13,
                "RuleName": "国际标准-CentOS 7安全基线检查Level1",
                "HostCount": 1,
                "FirstTime": "2022-07-18 13:33:12",
                "LastTime": "2022-07-21 21:25:01",
                "DetectStatus": 3,
                "Level": 2,
                "DetectResult": "result***",
                "PassedHostCount": 1,
                "NotPassedHostCount": 0
            }
        ],
        "RequestId": "d93119fb-5ea9-4dc4-8e1a-b878dc62c67c",
        "Total": 169
    }
}
```

