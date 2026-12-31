**Example 1: 获取可同步管辖帐号配置**



Input: 

```
tccli csip DescribeLogAnalysisAccessSyncList --cli-unfold-argument  \
    --MemberId mem-tencent-7d6290ba007164ef
```

Output: 
```
{
    "Response": {
        "SyncAccessConfigList": [
            {
                "AppId": 260146485,
                "ExistCreating": 0,
                "IsConfig": 1,
                "IsSameRegion": true,
                "MemberId": "mem-tencent-4bae661b8428da1a",
                "MigrationPhase": "",
                "NickName": "700002584758",
                "ProductAccessStatus": [
                    {
                        "IsConfig": 1,
                        "Product": "bhsaas"
                    }
                ],
                "Uin": "700002584758",
                "Version": "V1"
            }
        ],
        "RequestId": "cf124982-5281-4dac-897f-e97fce633473"
    }
}
```

