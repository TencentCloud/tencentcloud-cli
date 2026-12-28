**Example 1: 查询本地镜像资产总览**



Input: 

```
tccli csip DescribeLocalImageAssetOverview --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "BuildRiskCnt": 0,
        "ComponentCnt": 329,
        "ImageCnt": 34,
        "ImageScannedCnt": 32,
        "RemainingQuota": 9,
        "RiskImageCnt": 2,
        "SecretFileCnt": 6,
        "TimedScanTaskConfigCnt": 7,
        "TotalQuota": 28,
        "TrialQuota": 0,
        "UsedQuota": 19,
        "VirusCnt": 0,
        "VulCnt": 336,
        "RequestId": "e367e91d-87f3-473b-9634-941d7f1e17ec"
    }
}
```

