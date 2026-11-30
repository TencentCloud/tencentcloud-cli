**Example 1: 发送实时会话文本**



Input: 

```
tccli live SendAvatarRealtimeText --cli-unfold-argument  \
    --ChannelId vidu_s2_avatar_test \
    --Text 你好呀，我叫小雅 \
    --AudioUrl https://wsh-test-1303333058.cos.ap-guangzhou.myqcloud.com/%E7%A7%80%E5%9C%BA%E5%B1%95%E7%A4%BA/251006357_1513228069406219337.wav \
    --ActionText 微笑，打招呼 \
    --Interrupt False \
    --Voice Chinese (Mandarin)_News_Anchor \
    --Speed 1.0 \
    --EnableLLM False
```

Output: 
```
{
    "Response": {
        "AudioUrl": "https://wsh-test-1303333058.cos.ap-guangzhou.myqcloud.com/%E7%A7%80%E5%9C%BA%E5%B1%95%E7%A4%BA/251006357_1513228069406219337.wav",
        "ChannelId": "vidu_s2_avatar_test",
        "DurationMs": 106603,
        "LiveId": "1017622645455200256",
        "RequestId": "18824354-fd15-4d0e-b3f0-1a769129d5b2"
    }
}
```

