**Example 1: 回滚生产部署**



Input: 

```
tccli makers RevertDeployment --cli-unfold-argument  \
    --ZoneId zone-************ \
    --ProjectId makers-************ \
    --DeploymentId ************
```

Output: 
```
{
    "Response": {
        "DeploymentId": "************",
        "RequestId": "3c4ae4a9-298f-4c7d-883f-64e404784035"
    }
}
```

