**Example 1: 搜索session列表**

搜索session列表

Input: 

```
tccli bh SearchFileBySid --cli-unfold-argument  \
    --Sid d051b95b-aad7-45d8-9130-8aaa5c7f8293 \
    --AuditLog True \
    --Limit 20 \
    --Offset 0
```

Output: 
```
{
    "Response": {
        "SearchFileBySidResult": [
            {
                "Account": "root",
                "Action": 1,
                "DeviceDepartmentId": "1",
                "DeviceDepartmentName": "腾讯云",
                "FileCurr": "",
                "FileNew": "/data/net-6c56i112.sh",
                "FromIp": "111.206.96.148",
                "InstanceId": "ins-qyt83lho",
                "Method": 1,
                "Protocol": "SFTP",
                "Sid": "d051b95b-aad7-45d8-9130-8aaa5c7f8293",
                "SignValue": "6d7bea2eb24*************************************fde7d9ff0d8ddaae",
                "Size": 11383,
                "Time": "2026-12-10T15:57:50.025989533+08:00",
                "UserDepartmentId": "1",
                "UserDepartmentName": "腾讯云",
                "UserName": "testUserName"
            }
        ],
        "TotalCount": 1,
        "RequestId": "b17e3d3a-cc58-41ab-b06f-55652734617f"
    }
}
```

