**Example 1: 查询本地镜像漏洞概览列表**



Input: 

```
tccli csip DescribeLocalImageVulSummaryList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-1eea1069187aa5a6
```

Output: 
```
{
    "Response": {
        "ImageVulSummaryList": [
            {
                "AffectedLocalImageCount": 1,
                "FirstFoundTime": "2026-12-01T05:30:03+08:00",
                "ID": 6799,
                "LatestFoundTime": "2026-12-01T11:41:34+08:00",
                "OwnerAccountName": "****test1",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "VulInfo": {
                    "AffectProduct": "python,python,python,python,python",
                    "AffectVendor": "python,python,python,python,python",
                    "CVEID": "CVE-2007-4559",
                    "CVSSLevel": "CRITICAL",
                    "Category": "LINUX",
                    "CheckMethod": "VersionCompare",
                    "CvssScore": "9.8",
                    "DefendStatus": "NOT_ENABLED",
                    "EPSSScore": 0.8971,
                    "FixSolution": "目前厂商已经发布了升级补丁以修复这个安全问题，补丁下载链接：PythonSoftwareFoundationhttp://bugs.python.org/issue1044",
                    "KVERecord": false,
                    "Label": [
                        "远程利用"
                    ],
                    "Mechanism": "",
                    "Name": "Python tarfile 模块路径遍历漏洞(CVE-2007-4559)",
                    "PocId": "TVD-2007-9685",
                    "Precondition": "",
                    "PublishTime": "2007-08-28 09:17:00",
                    "RefLink": "http://mail.python.org/pipermail/python-dev/2007-August/074290.html,http://mail.python.org/pipermail/python-dev/2007-August/074292.html,https://bugzilla.redhat.com/show_bug.cgi?id=263261,http://secunia.com/advisories/26623,http://www.vupen.com/english/advisories/2007/3022,https://security.gentoo.org/glsa/202309-06",
                    "Remark": "",
                    "Summary": "Python是Python基金会的一套开源的、面向对象的程序设计语言。该语言具有可扩展、支持模块和包、支持多种平台等特点。 Python tarfile模块中的(1)extract和(2)extractall函数存在路径遍历漏洞，该漏洞允许用户辅助远程攻击者通过..TAR存档文件中文件名中的(dot dot)序列，该漏洞与CVE-2001-1267相关。",
                    "SupportFix": true
                }
            }
        ],
        "TotalCount": 336,
        "RequestId": "12c078aa-a438-4a03-b325-cd5b0eb49d44"
    }
}
```

