**Example 1: 编辑视频角色**



Input: 

```
tccli vod VideoCharacterSwap --cli-unfold-argument  \
    --Url https://*************************************************************************************************e-7889614e-0e2c-463f-ba3f-e58059a348ea_460724538.mp4 \
    --CharacterUrl https://*****************************************************************************.jpg \
    --SubAppId 221073 \
    --OutputConfig.StorageMode Permanent \
    --OutputConfig.MediaName myMedia \
    --OutputConfig.ClassId 0 \
    --OutputConfig.ExpireTime 2027-01-01T00:00:00Z \
    --SessionId mySessionId******** \
    --SessionContext mySessionContext \
    --TasksPriority 10 \
    --ExtInfo myExtInfo
```

Output: 
```
{
    "Response": {
        "TaskId": "2*****-VideoCharacte**************************************t",
        "RequestId": "cc9080bc-d305-4d8b-83c5-a1e2ab0f89fa"
    }
}
```

