**Example 1: 编辑角色**



Input: 

```
tccli vod VideoFaceSwap --cli-unfold-argument  \
    --Url https://************************************************************************************************************C591E7B6659432A6_1795165817843.mp4 \
    --Persons.0.SrcImages https://*****************************************************************************.jpg \
    --Persons.0.DstImage https://******************************************************************************.png \
    --SubAppId 221000 \
    --OutputConfig.StorageMode Temporary \
    --OutputConfig.MediaName myMedia \
    --OutputConfig.ClassId 0 \
    --OutputConfig.ExpireTime 2027-01-01T00:00:00Z \
    --SessionContext mySessionContext \
    --TasksPriority 10 \
    --ExtInfo myExtInfo
```

Output: 
```
{
    "Response": {
        "TaskId": "2*****-VideoFaceSwap-********************************t",
        "RequestId": "6b012999-0194-4cd5-a1a7-c10dc9bff724"
    }
}
```

