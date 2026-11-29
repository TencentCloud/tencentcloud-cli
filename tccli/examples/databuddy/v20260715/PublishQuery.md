**Example 1: 发布SQL脚本**



Input: 

```
tccli databuddy PublishQuery --cli-unfold-argument  \
    --QueryId 827504236005879808 \
    --WorkspaceId 17697667906247629 \
    --QueryConfig.Params e30= \
    --Storage.Content c2hvdyB0YWJsZXM7 \
    --Storage.StorageType 1
```

Output: 
```
{
    "Response": {
        "Data": {
            "Status": true
        },
        "RequestId": "509ed777-c5fb-42f6-8e45-9b6cf0f2fbe9"
    }
}
```

