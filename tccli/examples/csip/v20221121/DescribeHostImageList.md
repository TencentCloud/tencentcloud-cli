**Example 1: 1**



Input: 

```
tccli csip DescribeHostImageList --cli-unfold-argument  \
    --MemberId mem-tencent-*********f66e429 \
    --ClusterCaMD5 5f6523d********************63e8a
```

Output: 
```
{
    "Response": {
        "List": [
            {
                "AppID": 260083796,
                "ContainerCount": 1,
                "HostCount": 3,
                "ImageId": "sha256:da51256fd3e194ef4debeec281cf2a27dc66181e0195b9b0521d25569659565e",
                "ImageName": "ccr.ccs.tencentyun.com/yunjing_agent/agent:dev-latest",
                "ImageSize": 96151768,
                "ImageVersion": "dev-latest",
                "NickName": "多账号-管理员",
                "UpdateTime": "2026-08-10T08:28:56Z"
            }
        ],
        "TotalCount": 9,
        "RequestId": "e46d8dcc-2c4d-4f0c-bbb7-da4077a86124"
    }
}
```

