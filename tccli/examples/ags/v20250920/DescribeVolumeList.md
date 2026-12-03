**Example 1: 按 ID 查询 Volume**

通过稳定 VolumeId 精确查询 Volume 及其真实存储信息。

Input: 

```
tccli ags DescribeVolumeList --cli-unfold-argument  \
    --VolumeIds vol-********-****-****-*****************
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "VolumeSet": [
            {
                "AccessMode": "ReadWriteOnce",
                "CreatedAt": "2026-08-11T13:36:18Z",
                "MountedInstanceId": "rd*************************************w",
                "ReclaimPolicy": "Retain",
                "ReuseKey": "one",
                "Status": "ACTIVE",
                "Storage": {
                    "Cfs": {
                        "FileSystemId": "cfs-********",
                        "Path": "/"
                    }
                },
                "StorageType": "Cfs",
                "Tags": [
                    {
                        "Key": "purpose",
                        "Value": "manual-rwo-mounted"
                    }
                ],
                "UpdatedAt": "2026-08-11T13:36:18Z",
                "VolumeId": "vol-********-****-****-****-************",
                "VolumeName": "manual-rwo-template-20260811-213607-manual-rwo-20260811-213607-one",
                "VolumeTemplateId": "volt-********"
            }
        ],
        "RequestId": "5488abfb-024d-45e7-8ddb-280da7f7c90c"
    }
}
```

