**Example 1: 创建项目环境**



Input: 

```
tccli makers CreateEnvironment --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --ProjectId makers-a******zqqi \
    --Name staging \
    --Slug staging \
    --Branches release/* \
    --AutoDeploy True \
    --EnvVars.0.Key API_BASE_URL \
    --EnvVars.0.Value https://api.example.com \
    --EnvVars.0.Comment 接口地址
```

Output: 
```
{
    "Response": {
        "Slug": "staging",
        "RequestId": "192c2f22-5646-4c78-a2e1-e5d5d4ad8ccd"
    }
}
```

