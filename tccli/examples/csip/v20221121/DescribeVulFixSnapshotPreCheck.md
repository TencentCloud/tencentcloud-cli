**Example 1: 检查漏洞修复快照可用性**



Input: 

```
tccli csip DescribeVulFixSnapshotPreCheck --cli-unfold-argument  \
    --FixItems.0.VulId 10001 \
    --FixItems.0.InstanceIds lhins-a1b2c3d4 ins-e5f6g7h8
```

Output: 
```
{
    "Response": {
        "TotalCount": 2,
        "LighthouseCount": 1,
        "ReusableSnapshotCount": 0,
        "SnapshotUnavailableCount": 1,
        "Data": [
            {
                "InstanceId": "lhins-a1b2c3d4",
                "MachineName": "web-prod-02",
                "Region": "ap-guangzhou",
                "ReasonCode": "SNAPSHOT_QUOTA_EXHAUSTED",
                "ReasonMessage": "快照配额已用满"
            }
        ],
        "RequestId": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    }
}
```

