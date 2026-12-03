**Example 1: 更新 Volume 标签**

通过 VolumeId 更新独立 Volume 的标签。

Input: 

```
tccli ags UpdateVolume --cli-unfold-argument  \
    --VolumeId vol-a1b2c3d4 \
    --Tags.0.Key purpose \
    --Tags.0.Value skills \
    --Tags.1.Key owner \
    --Tags.1.Value agent-platform
```

Output: 
```
{
    "Response": {
        "RequestId": "req-update-volume-example"
    }
}
```

