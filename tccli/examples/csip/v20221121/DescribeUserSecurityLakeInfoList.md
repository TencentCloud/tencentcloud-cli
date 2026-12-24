**Example 1: 获取账号安全湖信息**



Input: 

```
tccli csip DescribeUserSecurityLakeInfoList --cli-unfold-argument  \
    --MemberId mem-68b808aa14568000
```

Output: 
```
{
    "Response": {
        "Count": 1,
        "List": [
            {
                "LogStorage": 50,
                "LogIngestion": 1000,
                "AppID": 1302114615,
                "IsSelfBuy": 2,
                "IsShared": 2,
                "NickName": "声声乌龙",
                "ShareFromAppID": 0,
                "Uin": "100011132178"
            }
        ],
        "RequestId": "7e6e0b47-0671-4021-9a11-8aeb1c03e459",
        "SelectedLogIngestion": 50,
        "SelectedLogStorage": 1000
    }
}
```

