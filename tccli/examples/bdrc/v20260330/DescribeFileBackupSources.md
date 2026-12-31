**Example 1: 查询数据源列表**



Input: 

```
tccli bdrc DescribeFileBackupSources --cli-unfold-argument  \
    --Filters.0.Name cloud-resource-id \
    --Filters.0.Values cfs-mevhkvw5
```

Output: 
```
{
    "Response": {
        "BackupSourceSet": [
            {
                "AgentStatus": "",
                "BackupCount": 0,
                "BackupSourceId": "bs-3qtelk0c",
                "BackupSourceName": "test-describe",
                "CloudResourceId": "cfs-mevhkvw5",
                "CreatedTime": "2026-09-28T14:28:00",
                "LatestBackupTime": "",
                "MediaConfig": {
                    "MountCommand": "",
                    "OccupiedSubnetIps": [],
                    "SubnetId": "subnet-acz7jgvw",
                    "VpcId": "vpc-5ccfnmj1",
                    "Zone": ""
                },
                "ResourceType": "CFS_AGENT"
            }
        ],
        "TotalCount": 1,
        "RequestId": "d86b850b-29a3-4c0a-95f4-0e1d9a0db3b4"
    }
}
```

