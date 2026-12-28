**Example 1: 查询本地镜像扫描子任务信息**



Input: 

```
tccli csip DescribeLocalImageScanSubTaskList --cli-unfold-argument  \
    --TaskId 10
```

Output: 
```
{
    "Response": {
        "SubTaskList": [
            {
                "FailedReason": "",
                "ImageId": "sha256:0a6fd0c56e0183c9df94162d8dfafecbbacd17b2d6164ee9c3de8e0f327b32ff",
                "ImageName": "ccr.ccs.tencentyun.com/tkeimages/monitor-agent@sha256:7917aac8d7e899066a77fcd91894e191183253b18930cec8b1aaece1ee52ea93",
                "OwnerAppId": 260000000,
                "ScanStatus": "SUCCESS",
                "Solution": "",
                "SubTaskId": 81
            }
        ],
        "TotalCount": 1,
        "RequestId": "a7ba01d7-f263-40a7-848f-193946cee9b5"
    }
}
```

