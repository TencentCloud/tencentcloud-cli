**Example 1: 查询镜像扫描CICD访问token列表**



Input: 

```
tccli csip DescribeImageCICDAccessTokenList --cli-unfold-argument  \
    --Filter.Filters.0.Name Name \
    --Filter.Filters.0.Values vincen
```

Output: 
```
{
    "Response": {
        "TokenList": [
            {
                "CICDScanFailReason": "请求仓库信息或下载镜像失败，网络连接失败或镜像不存在",
                "CICDScanSolution": "检查仓库安全组配置或重新同步镜像信息后重试",
                "IaCFileCnt": 0,
                "Id": 10241,
                "ImageCnt": 2,
                "LastCICDScanStatus": "FINISHED",
                "LastCICDScanTime": "2026-09-15T17:57:12+08:00",
                "LastIaCScanStatus": "NOT_SCANNED",
                "LastScanStatus": "SCANNED",
                "Name": "v*************1",
                "OwnerAccountName": "多账号-管理员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "Period": 90,
                "Token": "15a440b8-****-****-****-****0eb1"
            }
        ],
        "TotalCount": 4,
        "RequestId": "62fb58d0-ce53-425a-b224-3032f460740f"
    }
}
```

