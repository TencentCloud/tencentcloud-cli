**Example 1: 修改项目环境**



Input: 

```
tccli makers ModifyEnvironment --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --ProjectId makers-a******zqqi \
    --Slug staging \
    --Name staging-v2 \
    --Branches release/* hotfix/* \
    --AutoDeploy False \
    --EnvVars.0.Id 1024 \
    --EnvVars.0.Key API_BASE_URL \
    --EnvVars.0.Value https://api-v2.example.com \
    --EnvVars.0.Comment 接口地址
```

Output: 
```
{
    "Response": {
        "RequestId": "192c2f22-5646-4c78-a2e1-e5d5d4ad8ccd"
    }
}
```

