**Example 1: 查询共享账号与自购账号的防护额度**

两个账号共用订单账号的额度，另一个账号仅自购主机旗舰版授权

Input: 

```
tccli csip DescribeClusterDefendQuotaInfo --cli-unfold-argument  \
    --AppIDList 1302114600 1302114615 1302114620 \
    --MemberId mem-6wfo0fzks3 mem-85fo0fzks4 mem-95fo0fzks5
```

Output: 
```
{
    "Response": {
        "GroupList": [
            {
                "AppIDList": [
                    1302114600,
                    1302114615
                ],
                "HostLicense": {
                    "HasOrder": true,
                    "IsTrial": false,
                    "ElasticEnabled": true,
                    "OwnerAppID": 1302114600,
                    "OwnerUin": "100011132100",
                    "OwnerNickName": "飞快的云镜",
                    "CanExpand": true,
                    "Total": 20,
                    "Used": 13,
                    "Remain": 7,
                    "SharedAppList": [
                        {
                            "AppID": 1302114615,
                            "Uin": "100011132179",
                            "NickName": "青提乌龙"
                        }
                    ]
                },
                "ContainerCore": {
                    "HasOrder": true,
                    "IsTrial": false,
                    "ElasticEnabled": true,
                    "OwnerAppID": 1302114600,
                    "OwnerUin": "100011132100",
                    "OwnerNickName": "飞快的云镜",
                    "CanExpand": true,
                    "Total": 500,
                    "Used": 400,
                    "Remain": 100,
                    "SharedAppList": [
                        {
                            "AppID": 1302114615,
                            "Uin": "100011132179",
                            "NickName": "青提乌龙"
                        }
                    ]
                }
            },
            {
                "AppIDList": [
                    1302114620
                ],
                "HostLicense": {
                    "HasOrder": true,
                    "IsTrial": false,
                    "ElasticEnabled": true,
                    "OwnerAppID": 1302114620,
                    "OwnerUin": "100011132180",
                    "OwnerNickName": "声声乌龙",
                    "CanExpand": false,
                    "Total": 10,
                    "Used": 3,
                    "Remain": 7,
                    "SharedAppList": []
                },
                "ContainerCore": {
                    "HasOrder": false,
                    "IsTrial": false,
                    "ElasticEnabled": false,
                    "OwnerAppID": 0,
                    "OwnerUin": "",
                    "OwnerNickName": "",
                    "CanExpand": false,
                    "Total": 0,
                    "Used": 0,
                    "Remain": 0,
                    "SharedAppList": []
                }
            }
        ],
        "RequestId": "6f2b9e1a-3c4d-4e5f-8a7b-1c2d3e4f5a6b"
    }
}
```

