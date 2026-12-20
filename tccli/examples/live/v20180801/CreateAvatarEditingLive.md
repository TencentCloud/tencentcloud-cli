**Example 1: 不带PublishCdnUrl测试用例**



Input: 

```
tccli live CreateAvatarEditingLive --cli-unfold-argument  \
    --ChannelId *******_editing_test_2 \
    --ImageUrl https://************************************.myqcloud.com/change/2%E6%B1%89%E6%9C%8D.png \
    --EditingType virtual_tryon \
    --ImageUrls https://************************************.myqcloud.com/change/2.png
```

Output: 
```
{
    "Response": {
        "ChannelId": "*******_editing_test_2",
        "LiveId": "1008224608114978816",
        "Status": "waiting",
        "RequestId": "0c104bce-d2f4-4363-b463-cf46fab5519e"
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

**Example 3: V-avatar-s3模型测试**



Input: 

```
tccli live CreateAvatarEditingLive --cli-unfold-argument  \
    --ChannelId live_editing_s3_test \
    --Model V-avatar-s3 \
    --ImageUrls https://********************c**.*************myqcloud.com/change/2.png \
    --Prompt 把源视频中的人物，衣服换成本次传入的图片 \
    --Enhance true
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_editing_s3_test",
        "LiveId": "1031835427209744384",
        "RelayTaskId": "*****************************q***e***7**T*****************g*******I********************kNWWnBwA.",
        "Status": "waiting",
        "RequestId": "f7f6a008-4318-4016-bb2e-707c3061a7fa"
    }
}
```

