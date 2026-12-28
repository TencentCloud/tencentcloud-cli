**Example 1: 查询本地镜像木马病毒列表**



Input: 

```
tccli csip DescribeLocalImageVirusList --cli-unfold-argument  \
    --Filter.Filters.0.Name ImageId \
    --Filter.Filters.0.OperatorType 7 \
    --Filter.Filters.0.Values 1091230 \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-1eea1069187aa5a6
```

Output: 
```
{
    "Response": {
        "TotalCount": 8,
        "VirusList": [
            {
                "AffectedLocalImageCount": 1,
                "Category": "Engine_11,Engine_13,VDC,Engine_9,TAV,Engine_29",
                "CheckPlatform": "Engine_11,Engine_13,VDC,Engine_9,TAV,Engine_29",
                "Description": "Ramnit 是一个活跃多年的恶意软件家族，主要针对 Windows 系统。它被归类为多组件病毒，兼具蠕虫、木马和僵尸网络僵尸的功能。Ramnit 的主要感染途径是通过可移动驱动器（如U盘）和网络共享传播，并能窃取用户敏感信息（如浏览器Cookie、网上银行凭证）。它还会在受感染机器上开设后门，允许攻击者远程控制，构成严重安全威胁。",
                "FileMd5": "d4687724d096d6ba420884040bc8101c",
                "FileName": "specimen_d4687724d096d6ba420884040bc8101c",
                "FileSize": 336764,
                "FileType": "SCRIPT",
                "FirstDetectedTime": "2026-12-01T11:14:17+08:00",
                "Id": 990224,
                "ImageId": "1091230",
                "LatestDetectedTime": "2026-12-01T11:30:53+08:00",
                "OwnerAccountName": "成*******1",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "Path": "/samples/specimen_d4687724d096d6ba420884040bc8101c",
                "RiskLevel": "HIGH",
                "Suggestion": "一旦发现 Ramnit 感染，应立即断开网络连接以防数据外泄。使用专业的反恶意软件工具进行全盘扫描和清除，推荐使用具备专门清除工具的主流杀毒软件。更改所有重要账户的密码，并检查系统关键文件是否被篡改。为预防未来感染，应保持操作系统和软件更新，避免使用来历不明的U盘，并培养良好的网络安全意识，不要随意点击可疑链接或邮件附件。",
                "Tags": "SCRIPT",
                "VirusName": "Win32.Virus.Ramnit.Hajl",
                "VirusType": "Virus"
            }
        ],
        "RequestId": "39b7008c-d8cd-43f0-a5a4-7d1ac44e4c43"
    }
}
```

