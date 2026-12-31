**Example 1: 查询多个成员账号的配额信息**

管理员（AppID 1300448058）自行购买并共享给成员一，成员二无配额

Input: 

```
tccli csip DescribeUserNetScanInfoList --cli-unfold-argument  \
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
                "NetScanNum": 0,
                "UsedCount": 0,
                "IsShared": 2,
                "IsSelfBuy": 2,
                "ShareFromAppID": 0,
                "Role": "member",
                "Department": "",
                "CloudType": 0
            },
            {
                "AppID": 1300448058,
                "Uin": "100011132177",
                "NickName": "多账号-管理员",
                "NetScanNum": 5000,
                "UsedCount": 120,
                "IsShared": 2,
                "IsSelfBuy": 1,
                "ShareFromAppID": 1300448058,
                "Role": "admin",
                "Department": "安全部",
                "CloudType": 0
            },
            {
                "AppID": 1302114615,
                "Uin": "100011132179",
                "NickName": "多账号-成员一",
                "NetScanNum": 5000,
                "UsedCount": 120,
                "IsShared": 1,
                "IsSelfBuy": 2,
                "ShareFromAppID": 1300448058,
                "Role": "member",
                "Department": "安全部",
                "CloudType": 0
            }
        ],
        "Count": 3,
        "RequestId": "3f1c7a2e-9b4d-4e8a-8c61-5d2f0b7e9a13"
    }
}
```

**Example 2: 单账号查询**

未传 MemberId，查询当前登录账号自身；账号无配额时配额字段为 0

Input: 

```
tccli csip DescribeUserNetScanInfoList --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "List": [
            {
                "AppID": 1300448058,
                "Uin": "100011132177",
                "NickName": "多账号-管理员",
                "NetScanNum": 0,
                "UsedCount": 0,
                "IsShared": 2,
                "IsSelfBuy": 2,
                "ShareFromAppID": 0,
                "Role": "admin",
                "Department": "",
                "CloudType": 0
            }
        ],
        "Count": 1,
        "RequestId": "a7d2e4f1-6c3b-4b9e-8f20-1e5d9c3a7b46"
    }
}
```

