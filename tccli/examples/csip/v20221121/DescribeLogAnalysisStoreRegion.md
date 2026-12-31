**Example 1: 查询存储地域**



Input: 

```
tccli csip DescribeLogAnalysisStoreRegion --cli-unfold-argument  \
    --MemberId mem-tencent-77bf2bb9615af0c0
```

Output: 
```
{
    "Response": {
        "AllowedChangeRegion": true,
        "BackupExpireTime": "",
        "ChangePending": false,
        "NextChangeTime": "",
        "StoreRegion": "ap-guangzhou",
        "RequestId": "3c5c6db9-83c4-4f48-9f26-648d3a2381a4"
    }
}
```

