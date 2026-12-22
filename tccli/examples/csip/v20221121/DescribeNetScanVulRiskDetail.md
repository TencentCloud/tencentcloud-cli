**Example 1: 根据风险ID获取漏洞详情信息**



Input: 

```
tccli csip DescribeNetScanVulRiskDetail --cli-unfold-argument  \
    --RiskID 137260888c34b57576a615fa48d5b1fd \
    --MemberId mem-ali-ab7241b8d51ee7d9
```

Output: 
```
{
    "Response": {
        "VulRisk": {
            "AIJudge": "### 漏洞分析\n\nNocoDB 是一个基于 Node.js 的开源数据库和API服务器。用户枚举漏洞（User Enumeration Vulnerability）是指攻击者可以通过检测系统对不同用户输入的响应差异来识别出系统中存在的用户账户。这种漏洞可能导致攻击者通过猜测或枚举法获取到有效的用户列表，从而进一步尝试密码破解、钓鱼攻击或其他恶意行为。\n\n### 实际危害\n\n1. **信息泄露**：攻击者可以获取到系统中存在的用户列表，这些信息可能会被用于进一步的攻击，如钓鱼攻击、社会工程学攻击等。\n2. **提升攻击成功率**：知道用户列表后，攻击者可以更有针对性地进行密码破解、暴力破解等攻击，提高攻击成功率。\n3. **降低系统安全性**：如果攻击者能够确定某个用户存在，他们可能会更加专注于针对该用户的攻击，从而增加系统的风险。\n\n### 修复建议\n\n1. **响应消息的一致性**：确保系统对所有用户输入的响应是一致的，无论用户是否存在。例如，登录失败时不应提示用户“用户名不存在”或“密码错误”，而应统一提示“用户名或密码错误”。\n2. **限制尝试次数**：实施登录尝试次数限制，防止暴力破解攻击。\n3. **使用验证码**：在登录尝试一定次数后，要求用户输入验证码，增加攻击者的额外工作量。\n4. **日志记录和监控**：记录所有登录尝试，包括成功和失败的尝试，并设置监控系统以便及时发现异常行为。\n5. **定期安全审计**：定期对系统进行安全审计，检查是否存在其他潜在的安全漏洞。\n\n### 结论\n\n用户枚举漏洞是一个严重的安全问题，它可能导致信息泄露和提升攻击者的攻击成功率。通过实施上述修复建议，可以显著降低该漏洞带来的风险，提高系统的整体安全性。\n",
            "Appid": 477261422486494,
            "AssetTypeIconURL": "https:/*cloud-xspm-web-1258344699.c*s.ap-g*a*g*hou.myqcloud.com/*sset-icon/serverInstanceIcon**d.s*g",
            "EmRiskId": 26600,
            "FirstFindTime": "2026-11-12 19:01:04",
            "Host": "*7**6.1*.1*",
            "InstanceId": "i-b*16ac*a8rv0c**1*z*a",
            "InstanceName": "iZbp16acba8rv0clh13z5aZ",
            "InstanceType": "ecs_instance",
            "LastFindTime": "2026-11-12 19:01:04",
            "Port": 10000,
            "Provider": "alibaba",
            "RiskId": "137260888c34b57576a615fa48d5b1fd",
            "RiskLevel": "middle",
            "Status": 2,
            "Uin": "**7*945*1*935*5*",
            "VulDetail": "Request:\n```\r\nPOST /api/v1/auth/password/forgot HTTP/1.1\r\nHost: *7.*6.*9.*9:1**65\r\nUser-Agent: Mozilla/5.0 (Ubuntu; Linux i686) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36\r\nConnection: close\r\nContent-Length: 49\r\nAccept: application/json, text/plain, */*\r\nContent-Type: application/json\r\nOrigin: http://*7.*6.*9.1*:1*7*5\r\nReferer: http://*7.*6.*9.1*:1***5/forgot-password\r\nx-agent: yd-em-scan\r\nAccept-Encoding: gzip\r\n\r\n{\"email\":\"3LzsbXoE06aZ8BgFG7TKWtjF6fK@OF5FC.com\"}```\r\n=========================\r\n\r\nResponse:\r\n```\r\nHTTP/1.1 200 OK\r\nConnection: close\r\nContent-Length: 48\r\nContent-Type: application/json\r\nDate: Thu, 12 Nov 2026 07:28:42 GMT\r\nServer: Apache/2.4.58\r\n\r\n{\"message\":\"Your email has not been registered\"}\r```",
            "VulName": "NocoDB - User Enumeration",
            "VulUrl": "http*//4*****19.19:1**65"
        },
        "RequestId": "a1f52e86-8f8a-4ce5-a6e7-3d129a2ac28a"
    }
}
```

