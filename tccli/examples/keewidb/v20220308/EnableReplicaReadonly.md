**Example 1: 开启副本只读**



Input: 

```
tccli keewidb EnableReplicaReadonly --cli-unfold-argument  \
    --InstanceId kee-p04nodnb \
    --ReadonlyPolicy replication
```

Output: 
```
{
    "Response": {
        "TaskId": 4294994442,
        "RequestId": "197c85fb-4fc1-4146-869e-e476c9638bb7"
    }
}
```

