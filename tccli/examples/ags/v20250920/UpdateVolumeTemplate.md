**Example 1: 更新 VolumeTemplate**

通过 VolumeTemplateId 更新模板的默认容量和标签。

Input: 

```
tccli ags UpdateVolumeTemplate --cli-unfold-argument  \
    --VolumeTemplateId volt-a1b2c3d4 \
    --DefaultCapacity 100Gi \
    --Tags.0.Key purpose \
    --Tags.0.Value workspace \
    --Tags.1.Key env \
    --Tags.1.Value production
```

Output: 
```
{
    "Response": {
        "RequestId": "req-update-template-example"
    }
}
```

