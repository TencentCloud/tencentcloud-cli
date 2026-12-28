**Example 1: 查询本地镜像漏洞列表**



Input: 

```
tccli csip DescribeLocalImageVulList --cli-unfold-argument  \
    --Filter.Filters.0.Name ComponentId \
    --Filter.Filters.0.Values 152 \
    --Filter.Filters.0.OperatorType 7
```

Output: 
```
{
    "Response": {
        "ImageVulList": [
            {
                "FirstFoundTime": "2026-11-26T11:25:03+08:00",
                "ID": 2722,
                "ImageId": "3346",
                "LatestFoundTime": "2026-11-30T10:38:30+08:00",
                "OwnerAccountName": "多*****员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "VulInfo": {
                    "AffectProduct": "webkitgtk,debian_linux,debian_linux",
                    "AffectVendor": "webkitgtk,debian,debian",
                    "CVEID": "CVE-2022-30293",
                    "CVSSLevel": "HIGH",
                    "Category": "LINUX",
                    "CheckMethod": "VersionCompare",
                    "CvssScore": "7.5",
                    "DefendStatus": "NOT_ENABLED",
                    "EPSSScore": 0.00186,
                    "FixSolution": "1. 升级版本：官方已发布漏洞补丁及修复版本，请评估业务是否受影响后，升级 WebKitGTK 至 2.36.0 以上的安全版本。\n2. 系统升级建议：对于受影响的 Debian 10.0 和 Debian 11.0 系统，请及时执行系统更新命令（如 apt update && apt upgrade）以获取包含修复补丁的最新 WebKitGTK 软件包。",
                    "KVERecord": false,
                    "Label": [
                        "远程利用"
                    ],
                    "Mechanism": "",
                    "Name": "WebKitGTK 缓冲区错误漏洞(CVE-2022-30293)",
                    "PocId": "TVD-2022-10298",
                    "Precondition": "利用此漏洞需交互\n",
                    "PublishTime": "2022-05-06 13:15:00",
                    "RefLink": "https://github.com/ChijinZ/security_advisories/tree/master/webkitgtk-2.36.0,https://bugs.webkit.org/show_bug.cgi?id=237187,https://www.debian.org/security/2022/dsa-5155,https://www.debian.org/security/2022/dsa-5154,http://www.openwall.com/lists/oss-security/2022/05/30/1,https://security.gentoo.org/glsa/202208-39",
                    "Remark": "",
                    "Summary": "WebKitGTK是WebKit渲染引擎的全功能端口，适用于需要任何类型的Web集成的项目，包括混合HTML / CSS应用程序到成熟的Web浏览器。它提供WebKit的全部功能，适用于从台式计算机到手机，平板电脑和电视等嵌入式系统的各种系统。 WebKitGTK 2.36.0版本及之前版本存在安全漏洞，该漏洞源于WebCore/platform/graphics/texmap/TextureMapperLayer.cpp中的WebCore::TextureMapperLayer::setContentsLayer存在基于堆的缓冲区溢出。",
                    "SupportFix": true
                }
            }
        ],
        "TotalCount": 17,
        "RequestId": "bfc532af-7284-4d3b-b9ba-8c0909fd3d8b"
    }
}
```

