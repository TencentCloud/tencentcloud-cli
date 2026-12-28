**Example 1: 查询本地镜像资产详情**



Input: 

```
tccli csip DescribeLocalImageAssetDetail --cli-unfold-argument  \
    --Id 2735
```

Output: 
```
{
    "Response": {
        "Detail": {
            "BuildRiskCnt": 0,
            "CriticalLevelVirusCnt": 0,
            "CriticalLevelVulCnt": 0,
            "EmergencyVulCnt": 0,
            "HighLevelVirusCnt": 0,
            "HighLevelVulCnt": 0,
            "Id": "2735",
            "ImageCreateTime": "2026-08-24T15:11:05+08:00",
            "ImageDigest": "sha256:0a22eb8f3c19cae88adf7f5ff7349b8d81745ef881f6e147c8a6ce48ba25beac",
            "ImageId": "sha256:5bc70a9bd7d7d849d7eb429cb5de648af079870e892be779642d6bb63464946a",
            "ImageName": "ccr.ccs.tencentyun.com/tkeimages/csi-tencentcloud-cbs:v2.3.20",
            "ImageRepoAddress": "ccr.ccs.tencentyun.com/tkeimages/csi-tencentcloud-cbs",
            "ImageSize": 84203378,
            "ImageTag": "v2.3.20",
            "LowLevelVirusCnt": 0,
            "LowLevelVulCnt": 0,
            "MediumLevelVirusCnt": 0,
            "MediumLevelVulCnt": 0,
            "OwnerAccountName": "cwptest",
            "OwnerAppId": 260082268,
            "OwnerUin": "700002332361",
            "ScanStatus": 11,
            "SecretFileCnt": 0,
            "VirusCnt": 0,
            "VulCnt": 0
        },
        "RequestId": "bce9321a-fc4d-4740-8bc1-655bb05c4faa"
    }
}
```

