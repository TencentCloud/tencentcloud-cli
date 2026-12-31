**Example 1: 删除etcd快照**



Input: 

```
tccli cetcd DeleteEtcdSnapshot --cli-unfold-argument  \
    --InstanceId etcd-abcd1234 \
    --SnapshotName default-backup
```

Output: 
```
{
    "Response": {
        "RequestId": "13b59a2d-dd68-48ab-845e-8cba577eca6d"
    }
}
```

