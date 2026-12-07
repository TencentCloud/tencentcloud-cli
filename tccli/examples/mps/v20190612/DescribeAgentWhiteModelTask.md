**Example 1: 示例**



Input: 

```
tccli mps DescribeAgentWhiteModelTask --cli-unfold-argument  \
    --TaskId 1302608660-WmVideoTest-674cd6b0879c48892ef32a78a6a36222
```

Output: 
```
{
    "Response": {
        "BlenderUrl": "https://white-model-video-1300543852.cos.ap-guangzhou.myqcloud.com/1302608660-WmVideoTest-674cd6b0879c48892ef32a78a6a36222/walking.blend?********************************************************************************************************************************************************************************************************************************",
        "BriefUrl": "https://white-model-video-1300543852.cos.ap-guangzhou.myqcloud.com/1302608660-WmVideoTest-674cd6b0879c48892ef32a78a6a36222/brief.md?********************************************************************************************************************************************************************************************************************************",
        "RenderDuration": 124,
        "Status": "success",
        "Usage": {
            "CachedReadTokens": 156483,
            "InputTokens": 179785,
            "OutputTokens": 2711,
            "TotalTokens": 182496
        },
        "VideoUrl": "https://white-model-video-1300543852.cos.ap-guangzhou.myqcloud.com/1302608660-WmVideoTest-674cd6b0879c48892ef32a78a6a36222/walking.mp4?q-sign-algorithm=sha1&**********************************************************************************************************************************************************************************************************",
        "RequestId": "f4d8e56f-6873-4bf0-8a6d-73a6cc3045b1"
    }
}
```

