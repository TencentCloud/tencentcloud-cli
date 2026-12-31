**Example 1: 批量编辑多模块共享账号**

AKSK 共享两个账号（其中一个已自购被剔除），CSPM 关闭共享

Input: 

```
tccli csip ModifyShareQuota --cli-unfold-argument  \
    --MemberId mem-6wfo0fzks3 mem-85fo0fzks4 \
    --ModuleList.0.Module AKSK \
    --ModuleList.0.SharedAppIDList 1302114615 116732198 \
    --ModuleList.1.Module CSPM
```

Output: 
```
{
    "Response": {
        "Result": 0,
        "Msg": "success",
        "ModuleResults": [
            {
                "Module": "AKSK",
                "Status": true,
                "Msg": "success",
                "SuccessAppIDList": [
                    1302114615
                ],
                "SkippedAppIDList": [
                    {
                        "AppID": 116732198,
                        "Reason": "SELF_BOUGHT"
                    }
                ]
            },
            {
                "Module": "CSPM",
                "Status": true,
                "Msg": "success",
                "SuccessAppIDList": [],
                "SkippedAppIDList": []
            }
        ],
        "RequestId": "4a5e197b-1f6d-4e9f-8407-a2a54555716c"
    }
}
```

**Example 2: 部分模块失败**

IMAGE_SCAN 无有效订单导致该模块写入失败，CWP 正常写入

Input: 

```
tccli csip ModifyShareQuota --cli-unfold-argument  \
    --MemberId mem-6wfo0fzks3 \
    --ModuleList.0.Module CWP \
    --ModuleList.0.SharedAppIDList 1302114615 \
    --ModuleList.1.Module IMAGE_SCAN \
    --ModuleList.1.SharedAppIDList 1302114615
```

Output: 
```
{
    "Response": {
        "Result": 0,
        "Msg": "partial failure: IMAGE_SCAN",
        "ModuleResults": [
            {
                "Module": "CWP",
                "Status": true,
                "Msg": "success",
                "SuccessAppIDList": [
                    1302114615
                ],
                "SkippedAppIDList": []
            },
            {
                "Module": "IMAGE_SCAN",
                "Status": false,
                "Msg": "no active order",
                "SuccessAppIDList": [],
                "SkippedAppIDList": []
            }
        ],
        "RequestId": "b8f2c6d1-9064-4a53-8ff2-1c2f0e7a9d31"
    }
}
```

