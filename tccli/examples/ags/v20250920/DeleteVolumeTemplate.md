**Example 1: 删除 VolumeTemplate**

通过 VolumeTemplateId 删除指定模板；仍被活跃 Volume 引用时会删除失败。

Input: 

```
tccli ags DeleteVolumeTemplate --cli-unfold-argument  \
    --VolumeTemplateId volt-a1b2c3d4
```

Output: 
```
{
    "Response": {
        "RequestId": "req-delete-template-example"
    }
}
```

