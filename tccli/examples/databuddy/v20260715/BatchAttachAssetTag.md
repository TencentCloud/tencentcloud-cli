**Example 1: BatchAttachAssetTag 示例**

资产打标示例

Input: 

```
tccli databuddy BatchAttachAssetTag --cli-unfold-argument  \
    --WorkspaceId 17697667906247629 \
    --Items.0.AssetType TABLE \
    --Items.0.AssetGuid tccatalog.v1.uid2254701890013358136@251436191_ap-guangzhou_TABLE \
    --Items.0.Tags.0.TagId 429 \
    --Items.0.Tags.0.TagName ceshiyixia \
    --Items.0.Tags.0.TagValueId 324 \
    --Items.0.Tags.0.TagValue hello \
    --Items.0.Tags.0.Type 1 \
    --Items.0.Tags.0.CreateCustomTag True
```

Output: 
```
{
    "Response": {
        "Data": {
            "FailureCount": 0,
            "Results": [
                {
                    "Message": "成功",
                    "Success": true
                }
            ],
            "SuccessCount": 1
        },
        "RequestId": "b751ebf1-485b-43a8-96de-db4b1f58ef9e"
    }
}
```

