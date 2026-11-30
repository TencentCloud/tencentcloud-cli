**Example 1: 创建实时会话数字人**



Input: 

```
tccli live CreateAvatarRealtimeSession --cli-unfold-argument  \
    --ChannelId vidu_s2_avatar_test \
    --ImageUrl https://wsh-test-1303333058.cos.ap-guangzhou.myqcloud.com/%E7%A7%80%E5%9C%BA%E5%B1%95%E7%A4%BA/live_avatar_show.png \
    --ActionEnabled True \
    --ActionLibraryId 0 \
    --Moderation disabled \
    --IdleMotionEnabled false \
    --PublishCdnUrl rtmp://5000.livepush.myqcloud.com/live/vidu_s2_avatar_test?txSecret=3f935d243a3ee2f49cf5784d68b9b43f&txTime=6c05602e
```

Output: 
```
{
    "Response": {
        "ChannelId": "vidu_s2_avatar_test",
        "LiveId": "1017622645455200256",
        "Status": "waiting",
        "RequestId": "f1f1a27d-9e5f-4670-a9ba-0d74985cedfb"
    }
}
```

