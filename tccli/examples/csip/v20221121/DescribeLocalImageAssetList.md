**Example 1: 查询本地镜像资产列表**



Input: 

```
tccli csip DescribeLocalImageAssetList --cli-unfold-argument  \
    --Filter.Limit 50 \
    --Filter.Offset 50 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "ImageList": [
            {
                "BuildRiskCnt": 0,
                "CriticalLevelBuildRiskCnt": 0,
                "CriticalLevelSecretFileCnt": 0,
                "CriticalLevelVirusCnt": 0,
                "CriticalLevelVulCnt": 0,
                "EmergencyVulCnt": 0,
                "HighLevelBuildRiskCnt": 0,
                "HighLevelSecretFileCnt": 0,
                "HighLevelVirusCnt": 0,
                "HighLevelVulCnt": 0,
                "Id": "1089101",
                "ImageCreateTime": "2021-09-16T02:20:05+08:00",
                "ImageDigest": "",
                "ImageId": "sha256:5d0da3dc976460b72c77d94c8a1ad043720b0416bfc16c52c45d4847e53fadb6",
                "ImageName": "centos:latest",
                "ImageRepoAddress": "centos",
                "ImageSize": 231268856,
                "ImageTag": "latest",
                "IsLatestImage": false,
                "LatestScanTime": "2026-12-07T11:15:00+08:00",
                "LowLevelVirusCnt": 0,
                "LowLevelVulCnt": 0,
                "MediumLevelVirusCnt": 0,
                "MediumLevelVulCnt": 0,
                "OwnerAccountName": "管****************t",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "RiskCnt": 0,
                "ScanFailReason": "扫描额度不足",
                "ScanSolution": "请扩容后重试",
                "ScanStatus": "SCAN_EXCEPTION",
                "SecretFileCnt": 0,
                "VirusCnt": 0,
                "VulCnt": 0
            }
        ],
        "TotalCount": 103,
        "RequestId": "44c807bf-8ba8-4ef3-b783-4de407171293"
    }
}
```

