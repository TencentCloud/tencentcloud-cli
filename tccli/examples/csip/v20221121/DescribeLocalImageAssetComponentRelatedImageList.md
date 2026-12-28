**Example 1: 查询本地镜像组件关联镜像列表**



Input: 

```
tccli csip DescribeLocalImageAssetComponentRelatedImageList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --Id 14829942 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "ImageList": [
            {
                "BuildRiskCnt": 8,
                "CriticalLevelBuildRiskCnt": 0,
                "CriticalLevelSecretFileCnt": 0,
                "CriticalLevelVirusCnt": 0,
                "CriticalLevelVulCnt": 0,
                "EmergencyVulCnt": 0,
                "HighLevelBuildRiskCnt": 1,
                "HighLevelSecretFileCnt": 0,
                "HighLevelVirusCnt": 0,
                "HighLevelVulCnt": 0,
                "Id": "3316",
                "ImageCreateTime": "2025-03-24T15:47:39+08:00",
                "ImageDigest": "sha256:0c938b7a0cad0ac423da577e35959afba789fc64350aae4cb415b200cf1fe479",
                "ImageId": "sha256:99ad318377a9d7c09ea90f5764d9de4dc52c372547efc51884f6bd7fe3dee666",
                "ImageName": "ccr.ccs.tencentyun.com/tkeimages/hyperkube:v1.30.0-tke.8",
                "ImageRepoAddress": "ccr.ccs.tencentyun.com/tkeimages/hyperkube",
                "ImageSize": 197056128,
                "ImageTag": "v1.30.0-tke.8",
                "IsLatestImage": false,
                "LatestScanTime": "2026-11-30T10:09:39+08:00",
                "LowLevelVirusCnt": 0,
                "LowLevelVulCnt": 0,
                "MediumLevelVirusCnt": 0,
                "MediumLevelVulCnt": 0,
                "OwnerAccountName": "多*****员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "RiskCnt": 8,
                "ScanStatus": "FINISHED",
                "SecretFileCnt": 0,
                "VirusCnt": 0,
                "VulCnt": 0
            }
        ],
        "TotalCount": 1,
        "RequestId": "fe23a443-1dd3-4a2c-a8e5-3696570ab2bc"
    }
}
```

