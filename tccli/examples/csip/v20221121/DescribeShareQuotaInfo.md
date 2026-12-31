**Example 1: 管理员查询共享配额回显**

管理员勾选两个组织成员账号后回显各模块共享状态

Input: 

```
tccli csip DescribeShareQuotaInfo --cli-unfold-argument  \
    --MemberId mem-6wfo0fzks3 mem-85fo0fzks4
```

Output: 
```
{
    "Response": {
        "List": [
            {
                "Module": "DNS",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": ""
            },
            {
                "Module": "DSPM",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": ""
            },
            {
                "Module": "AKSK",
                "HasOrder": true,
                "SharedAppIDList": [
                    116732198
                ],
                "ShareableAppIDList": [
                    116732198
                ],
                "NonShareableReason": ""
            },
            {
                "Module": "CSPM",
                "HasOrder": true,
                "SharedAppIDList": [],
                "ShareableAppIDList": [
                    1302114615
                ],
                "NonShareableReason": ""
            },
            {
                "Module": "SDL",
                "HasOrder": true,
                "SharedAppIDList": [],
                "ShareableAppIDList": [
                    1302114615,
                    116732198
                ],
                "NonShareableReason": ""
            },
            {
                "Module": "CWP",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": ""
            },
            {
                "Module": "IMAGE_SCAN",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": ""
            },
            {
                "Module": "CONTAINER",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": ""
            },
            {
                "Module": "NET_SCAN",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": ""
            }
        ],
        "AppInfoList": [
            {
                "AppID": 116732198,
                "Uin": "100011132178",
                "NickName": "多账号-成员二",
                "CloudType": 0
            },
            {
                "AppID": 1302114615,
                "Uin": "100011132179",
                "NickName": "多账号-成员一",
                "CloudType": 0
            }
        ],
        "RequestId": "3a7e0b47-0671-4021-9a11-8aeb1c03e460"
    }
}
```

**Example 2: 单账号查询不可共享原因**

为单个成员账号查询各模块共享状态与不可共享原因

Input: 

```
tccli csip DescribeShareQuotaInfo --cli-unfold-argument  \
    --MemberId mem-6wfo0fzks3
```

Output: 
```
{
    "Response": {
        "List": [
            {
                "Module": "DNS",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": "NO_ORDER"
            },
            {
                "Module": "DSPM",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": "NO_ORDER"
            },
            {
                "Module": "AKSK",
                "HasOrder": true,
                "SharedAppIDList": [
                    116732198
                ],
                "ShareableAppIDList": [
                    116732198
                ],
                "NonShareableReason": ""
            },
            {
                "Module": "CSPM",
                "HasOrder": true,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": "SHARED_BY_OTHER"
            },
            {
                "Module": "SDL",
                "HasOrder": true,
                "SharedAppIDList": [],
                "ShareableAppIDList": [
                    116732198
                ],
                "NonShareableReason": ""
            },
            {
                "Module": "CWP",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": "NO_ORDER"
            },
            {
                "Module": "IMAGE_SCAN",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": "NO_ORDER"
            },
            {
                "Module": "CONTAINER",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": "NO_ORDER"
            },
            {
                "Module": "NET_SCAN",
                "HasOrder": false,
                "SharedAppIDList": [],
                "ShareableAppIDList": [],
                "NonShareableReason": "NO_ORDER"
            }
        ],
        "AppInfoList": [
            {
                "AppID": 116732198,
                "Uin": "100011132178",
                "NickName": "多账号-成员二",
                "CloudType": 0
            }
        ],
        "RequestId": "9c1e2b34-5a6d-4e0f-8b21-3c9d0a7f4e55"
    }
}
```

