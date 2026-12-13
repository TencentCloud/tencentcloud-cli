**Example 1: 1**



Input: 

```
tccli oceanus DescribeJobSavepoint --cli-unfold-argument  \
    --JobId cql-9rd9wyt8 \
    --Limit 0 \
    --Offset 10 \
    --WorkSpaceId space-1mf4ifi6
```

Output: 
```
{
    "Response": {
        "RunningSavepoint": [],
        "RunningTotalNumber": 0,
        "Savepoint": [
            {
                "CheckpointSize": 0,
                "CreateTime": 1783499654,
                "Description": "作业运行时自动生成的快照",
                "FlinkVersion": "Flink-1.16",
                "Id": 0,
                "IsIncremental": "UNSUPPORTED",
                "JobRuntimeId": 54941,
                "Path": "cosn://test-hk-1315051789/1315051789/700000724569/cql-9rd9wyt8/23/flink-checkpoints/ffffffffd43ab16d0000000000000000/chk-31",
                "PathStatus": 1,
                "RecordType": 2,
                "SerialId": "svp-87s6tlxk",
                "Size": 49605,
                "Status": 1,
                "TimeConsuming": 3,
                "Timeout": 0,
                "UpdateTime": 1783499657,
                "VersionId": 4
            }
        ],
        "TotalNumber": 9,
        "RequestId": "048dd317-2910-417e-993c-c8f4c56f7178"
    }
}
```

