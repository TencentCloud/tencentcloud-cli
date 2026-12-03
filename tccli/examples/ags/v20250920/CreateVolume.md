**Example 1: 创建 COS Volume**

直接指定真实 COS 存储信息和存储角色创建独立 Volume。

Input: 

```
tccli ags CreateVolume --cli-unfold-argument  \
    --VolumeName coding-agent-skills \
    --AccessMode ReadWriteMany \
    --StorageType Cos \
    --Storage.Cos.Endpoint agent-assets.cos.ap-guangzhou.myqcloud.com \
    --Storage.Cos.BucketName agent-assets \
    --Storage.Cos.BucketPath skills/coding-agent \
    --StorageRoleArn qcs::cam::uin/10001:roleName/AGSCOSRole \
    --Tags.0.Key purpose \
    --Tags.0.Value skills \
    --ClientToken create-volume-coding-agent-skills
```

Output: 
```
{
    "Response": {
        "RequestId": "req-create-volume-example"
    }
}
```

