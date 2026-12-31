**Example 1: 删除etcd备份策略**



Input: 

```
tccli cetcd DeleteEtcdSnapshotPolicy --cli-unfold-argument  \
    --InstanceId etcd-abcd1234 \
    --SnapshotPolicyName default-policy
```

Output: 
```
{
    "Response": {
        "RequestId": "13b59a2d-dd68-48ab-845e-8cba577eca6d"
    }
}
```

