**Example 1: 按 ID 查询 VolumeTemplate**

通过稳定 VolumeTemplateId 精确查询模板。

Input: 

```
tccli ags DescribeVolumeTemplateList --cli-unfold-argument  \
    --VolumeTemplateIds volt-********
```

Output: 
```
{
    "Response": {
        "VolumeTemplateSet": [
            {
                "VolumeTemplateId": "volt-********",
                "VolumeTemplateName": "e2e-vt-tag-other-a7802d47",
                "StorageType": "Cos",
                "StorageSpec": {
                    "Cos": {
                        "Endpoint": "e****************************cos.ap-chongqing.myqcloud.com",
                        "BucketName": "e***************************",
                        "BucketPathPattern": "/tag-filter/e2e-vt-tag-other-a7802d47"
                    }
                },
                "VolumeNamePattern": "volume-${reuse_key}",
                "AccessMode": "ReadWriteMany",
                "ReclaimPolicy": "Retain",
                "Status": "ACTIVE",
                "Tags": [
                    {
                        "Key": "e2e-filter",
                        "Value": "other"
                    }
                ],
                "CreatedAt": "2026-09-08T03:20:08Z",
                "UpdatedAt": "2026-09-08T03:20:09Z"
            }
        ],
        "TotalCount": 1,
        "RequestId": "69367601-7350-4d01-ba66-324efd2e2885"
    }
}
```

