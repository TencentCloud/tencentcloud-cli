**Example 1: 修改字段值替换规则**

将匹配指定前缀的用户标识统一替换为 anonymous_user，并将规则保存为停用状态。调用前，请将 AppId 换成自己的应用 ID，再调用 DescribeTDEMFieldTransformRules 查询该应用下的规则，并将 Id 换成目标规则 ID。

Input: 

```
tccli rum ModifyTDEMFieldTransformRule --cli-unfold-argument  \
    --Id 33 \
    --AppId 11 \
    --TargetField user_id \
    --MatchType prefix \
    --MatchPattern test2_ \
    --TransformAction replace \
    --Name 修改名称 \
    --ReplaceValue anonymous_user \
    --Priority 1 \
    --Enabled False
```

Output: 
```
{
    "Response": {
        "Rule": {
            "AppId": "11",
            "CreatedAt": "2026-12-02 15:40:50",
            "CreatedBy": "7000****2416",
            "Enabled": false,
            "Id": 33,
            "MatchPattern": "test2_",
            "MatchType": "prefix",
            "Name": "修改名称",
            "Priority": 1,
            "ReplaceValue": "anonymous_user",
            "TargetField": "user_id",
            "TransformAction": "replace",
            "UpdatedAt": "2026-12-02 15:49:35",
            "UpdatedBy": "7000****2416"
        },
        "RequestId": "3de88fb6-3b72-47d2-9f52-572910c17814"
    }
}
```

