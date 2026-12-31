**Example 1: 创建实时会话数字人**



Input: 

```
tccli live CreateAvatarRealtimeSession --cli-unfold-argument  \
    --ChannelId vidu_s2_avatar_test \
    --ImageUrl https://************************************.myqcloud.com/%E7%A7%80%E5%9C%BA%E5%B1%95%E7%A4%BA/live_avatar_show.png \
    --ActionEnabled True \
    --ActionLibraryId 0 \
    --Moderation disabled \
    --IdleMotionEnabled false \
    --PublishCdnUrl rtmp://**************myqcloud.com/live/*******_avatar_test?txSecret=********************************&txTime=********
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

**Example 2: V-avatar-s3模型测试用例**



Input: 

```
tccli live CreateAvatarRealtimeSession --cli-unfold-argument  \
    --ChannelId live_avatar_s3_test \
    --ImageUrl https://************************************.myqcloud.com/%E7%A7%80%E5%9C%BA%E5%B1%95%E7%A4%BA/live_avatar_show1.png \
    --Model V-avatar-s3 \
    --Persona 你是一个暖心的邻家小妹妹
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_avatar_s3_test",
        "LiveId": "1031798224286912512",
        "Status": "waiting",
        "RequestId": "23b80cd4-9dd3-4d87-95ee-461d0155f911"
    }
}
```

