**Example 1: 音色设计**



Input: 

```
tccli trtc VoiceDesign --cli-unfold-argument  \
    --SdkAppId 1000000222 \
    --VoiceName test_voice \
    --Prompt 专业的客服声音 \
    --PreviewText 你好 \
    --Model flow_01_ex
```

Output: 
```
{
    "Response": {
        "PreviewVoices": [
            {
                "PreviewAudio": "https://tts-clone-1258344699.cos.ap-beijing.myqcloud.com/dev-ex/1*0001****/preview/m**_test_voice_xekbb0n9x477tluqkut33.mp3?q-sign-algorithm=sha1&q-ak=**ID*EVYLuDF0UhdIhphJfkY5MM6ZlgKhndC&q-si***time=1795677989%3B1795764449&q-key-time=179567*989%3B1795764449&q-header-list=host*q-url-param-list=&q-signatur*=f5b460875d1c2172ba9f*4c*f595a5*8d*c2ead1",
                "VoiceId": "m**_test_voice_xek*b0*9x47*tluq*ut3*"
            }
        ],
        "RequestId": "73220492-b0ad-475a-be63-0ac269d58d4e"
    }
}
```

