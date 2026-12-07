**Example 1: 查询源端存在的可迁移的账号**



Input: 

```
tccli dts DescribeMigrateAccountList --cli-unfold-argument  \
    --JobId dts-40joak4i
```

Output: 
```
{
    "Response": {
        "Items": [
            {
                "Account": "'dts'@'%'",
                "Grants": "GRANT SELECT ON *.* TO `dts`@`%`\nGRANT `role1`@`%`,`role2`@`%` TO `dts`@`%`"
            }
        ],
        "TotalCount": 6,
        "RequestId": "d85181d3-290c-4f24-a4db-777eb9dfcdb0"
    }
}
```

