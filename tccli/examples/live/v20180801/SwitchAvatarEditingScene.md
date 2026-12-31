**Example 1: V-avatar-s3模型测试**



Input: 

```
tccli live SwitchAvatarEditingScene --cli-unfold-argument  \
    --ChannelId live_editing_s3_test \
    --Model V-avatar-s3 \
    --Prompt 把源视频中的人物，衣服换成本次传入的图片,背景和动作不变 \
    --Images https://***-t*****30333*********************.myqcloud.com/change/1.png \
    --Enhance True
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_editing_s3_test",
        "LiveId": "1035090032148365312",
        "Status": "pending",
        "SwitchId": "50026b62-4af5-4b66-a410-3bdcbae32af5",
        "RequestId": "32e1ca19-b861-469f-a2d5-808a4b2b4e32"
    }
}
```

