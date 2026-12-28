**Example 1: 查询多个成员账号的配额信息**

管理员（AppID 1300448058）自行购买并共享给成员一，成员二无配额

Input: 

```
tccli csip DescribeUserImageScanInfoList --cli-unfold-argument  \
    --MemberId mem-6wfo0fzks3 mem-85fo0fzks4 mem-9kfo0fzks5
```

Output: 
```
{
    "Response": {
        "List": [
            {
                "AppID": 116732198,
                "Uin": "100011132178",
                "NickName": "多账号-成员二",
                "ImageScanNum": 0,
                "UsedCount": 0,
                "TrialStatus": 0,
                "IsShared": 2,
                "IsSelfBuy": 2,
                "ShareFromAppID": 0,
                "ShareFromNickName": "",
                "Role": "member",
                "Department": "",
                "CloudType": 0
            },
            {
                "AppID": 1300448058,
                "Uin": "100011132177",
                "NickName": "多账号-管理员",
                "ImageScanNum": 1000,
                "UsedCount": 30,
                "TrialStatus": 0,
                "IsShared": 2,
                "IsSelfBuy": 1,
                "ShareFromAppID": 1300448058,
                "ShareFromNickName": "多账号-管理员",
                "Role": "admin",
                "Department": "安全部",
                "CloudType": 0
            },
            {
                "AppID": 1302114615,
                "Uin": "100011132179",
                "NickName": "多账号-成员一",
                "ImageScanNum": 1000,
                "UsedCount": 30,
                "TrialStatus": 0,
                "IsShared": 1,
                "IsSelfBuy": 2,
                "ShareFromAppID": 1300448058,
                "ShareFromNickName": "多账号-管理员",
                "Role": "member",
                "Department": "安全部",
                "CloudType": 0
            }
        ],
        "Count": 3,
        "RequestId": "5b2c9e1a-7d3f-4c8b-9a10-2e6f4d8c1b37"
    }
}
```

**Example 2: 单账号查询**

未传 MemberId，查询当前登录账号自身；账号无配额时配额字段为 0

Input: 

```
tccli csip DescribeUserImageScanInfoList --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "List": [
            {
                "AppID": 1300448058,
                "Uin": "100011132177",
                "NickName": "多账号-管理员",
                "ImageScanNum": 0,
                "UsedCount": 0,
                "TrialStatus": 0,
                "IsShared": 2,
                "IsSelfBuy": 2,
                "ShareFromAppID": 0,
                "ShareFromNickName": "",
                "Role": "admin",
                "Department": "",
                "CloudType": 0
            }
        ],
        "Count": 1,
        "RequestId": "8e4f1a2b-3c5d-4e6f-9a7b-0c1d2e3f4a5b"
    }
}
```

