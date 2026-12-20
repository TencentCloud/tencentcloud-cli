**Example 1: 切换实时编辑场景**



Input: 

```
tccli live SwitchAvatarEditingScene --cli-unfold-argument  \
    --ChannelId *******_editing_test_2 \
    --EditingType virtual_tryon \
    --ImageUrl https://************************************.myqcloud.com/change/1%E5%8F%A4%E9%A3%8E.png \
    --ImageUrls https://************************************.myqcloud.com/change/1.png
```

Output: 
```
{
    "Response": {
        "ChannelId": "vidu_s2_editing_test_2",
        "LiveId": "1008224608114978816",
        "RequestId": "3bee3e96-48ab-46b8-ac6a-238467576596"
    }
}
```

**Example 2: V-avatar-s3模型测试**



Input: 

```
tccli live SwitchAvatarEditingScene --cli-unfold-argument  \
    --ChannelId live_editing_s3_test \
    --Model V-avatar-s3 \
    --Prompt 把源视频中的人物，衣服换成本次传入的图片 \
    --ImageUrls https://************************************.myqcloud.com/change/1.png \
    --Enhance true
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_editing_s3_test",
        "LiveId": "1031835427209744384",
        "Status": "pending",
        "SwitchId": "06a30c4e-f505-49c5-a609-ce1bc05f28f5",
        "RequestId": "5ab70e17-6949-4f03-9b2e-aa2c725c10e7"
    }
}
```

