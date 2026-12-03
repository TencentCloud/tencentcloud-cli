**Example 1: 删除 Volume**

通过 VolumeId 删除指定 Volume 的控制面记录。

Input: 

```
tccli ags DeleteVolume --cli-unfold-argument  \
    --VolumeId vol-a1b2c3d4 \
    --VolumeName ***-vol-9b36c845
```

Output: 
```
{
    "Response": {
        "RequestId": "req-delete-volume-example"
    }
}
```

