**Example 1: V-avatar-s3模型测试**



Input: 

```
tccli live CreateAvatarEditingLive --cli-unfold-argument  \
    --ChannelId live_editing_s3_test \
    --Model V-avatar-s3 \
    --Images https://************************************.myqcloud.com/change/2.png \
    --Prompt 把源视频中的人物，衣服换成本次传入的图片,背景和动作不变 \
    --Enhance True
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_editing_s3_test",
        "LiveId": "1035090032148365312",
        "RelayTaskId": "D0e38YhRsgb5c2z4+Idmoh5h4h5UU4AfVbB-p7FuTpgGm+Iw9pP0FOpOYkgdMNK52kIoPlhHxcfuxltDvlGLa437xqyh9AA.",
        "Status": "waiting",
        "RequestId": "030a8271-1e96-412b-b89c-67727e2c6a32"
    }
}
```

**Example 2: 带有PublishCdnUrl测试用例**



Input: 

```
tccli live CreateAvatarEditingLive --cli-unfold-argument  \
    --ChannelId *******_editing_test \
    --ImageUrl https://************************************.myqcloud.com/change/2%E6%B1%89%E6%9C%8D.png \
    --EditingType virtual_tryon \
    --PublishCdnUrl rtmp://*************.myqcloud.com/live/*******_editing_test1?txSecret=********************************&txTime=********
```

Output: 
```
{
    "Response": {
        "ChannelId": "*******_editing_test",
        "LiveId": "1027369565031514112",
        "RelayTaskId": "****r***s*********9EpAkYLSOgJm4f********************FOpOYkgdM****kI********************CulnMbgA.",
        "Status": "waiting",
        "RequestId": "e2a6f4a7-9b78-43f6-b341-68eb9e365422"
    }
}
```

