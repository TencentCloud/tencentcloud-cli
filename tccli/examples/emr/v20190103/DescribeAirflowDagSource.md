**Example 1: 获取集群当前day源**



Input: 

```
tccli emr DescribeAirflowDagSource --cli-unfold-argument  \
    --InstanceId emr-1ul1bzg8
```

Output: 
```
{
    "Response": {
        "DagSource": {
            "Cfs": {
                "Directory": "/",
                "FileSystemId": "cfs-0ko20vir"
            },
            "Enabled": true,
            "Type": "CFS"
        },
        "RequestId": "e2d3a3b8-dd89-49f9-a3e7-1e61375b314a"
    }
}
```

