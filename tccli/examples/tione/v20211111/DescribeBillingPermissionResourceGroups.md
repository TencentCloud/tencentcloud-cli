**Example 1: 查询有权限的资源组**



Input: 

```
tccli tione DescribeBillingPermissionResourceGroups --cli-unfold-argument  \
    --TiProjectId 1959084930629697536 \
    --ResourceGroupIds rsg-wxvs9qg9
```

Output: 
```
{
    "Response": {
        "ResourceGroups": [
            {
                "ResourceGroupId": "rsg-wxvs9qg9",
                "SpaceEditEnabled": false
            }
        ],
        "RequestId": "c6eaf569-569d-4883-b172-84d2ecf07249"
    }
}
```

