**Example 1: 实时会话切换提示**



Input: 

```
tccli live SwitchAvatarRealtimePrompt --cli-unfold-argument  \
    --ChannelId vidu_s2_avatar_test \
    --OpType switch \
    --Images.0.ImageUri https://wsh-test-1303333058.cos.ap-guangzhou.myqcloud.com/change/2%E6%B1%89%E6%9C%8D.png \
    --Images.0.ImageId 1 \
    --Images.0.Kind garment \
    --Images.0.UserText 给模特换上衣服
```

Output: 
```
{
    "Response": {
        "ChannelId": "vidu_s2_avatar_test",
        "ImageNum": 1,
        "LiveId": "1017622645455200256",
        "OpType": "switch",
        "RequestId": "dfbb9954-4053-4718-81e9-f148fb38bde8"
    }
}
```

