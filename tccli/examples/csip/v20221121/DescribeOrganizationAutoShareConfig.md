**Example 1: 未配置时查询默认回显**

集团尚未保存自动共享配置，返回关闭状态与默认订单账号

Input: 

```
tccli csip DescribeOrganizationAutoShareConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "Enabled": false,
        "OwnerAppID": 1302114615,
        "OwnerInvalidReason": "",
        "OwnerManageAllMembers": true,
        "AccountScope": "",
        "ModuleList": [
            {
                "Module": "DNS",
                "Enabled": false
            },
            {
                "Module": "DSPM",
                "Enabled": false
            },
            {
                "Module": "AKSK",
                "Enabled": false
            },
            {
                "Module": "CSPM",
                "Enabled": false
            },
            {
                "Module": "SDL",
                "Enabled": false
            },
            {
                "Module": "CWP",
                "Enabled": false
            },
            {
                "Module": "IMAGE_SCAN",
                "Enabled": false
            },
            {
                "Module": "CONTAINER",
                "Enabled": false
            },
            {
                "Module": "NET_SCAN",
                "Enabled": false
            }
        ],
        "OwnerAccountList": [
            {
                "AppID": 1302114615,
                "Uin": "100011132179",
                "NickName": "多账号-成员一",
                "CloudType": 0,
                "ManageAllMembers": true
            }
        ],
        "RequestId": "3a7e0b47-0671-4021-9a11-8aeb1c03e460"
    }
}
```

**Example 2: 已开启配置的查询回显**

已开启自动共享且仅共享给管理员，回显订单账号与各模块开启状态

Input: 

```
tccli csip DescribeOrganizationAutoShareConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "Enabled": true,
        "OwnerAppID": 1302114615,
        "OwnerInvalidReason": "",
        "OwnerManageAllMembers": true,
        "AccountScope": "ADMIN",
        "ModuleList": [
            {
                "Module": "DNS",
                "Enabled": false
            },
            {
                "Module": "DSPM",
                "Enabled": false
            },
            {
                "Module": "AKSK",
                "Enabled": true
            },
            {
                "Module": "CSPM",
                "Enabled": true
            },
            {
                "Module": "SDL",
                "Enabled": true
            },
            {
                "Module": "CWP",
                "Enabled": false
            },
            {
                "Module": "IMAGE_SCAN",
                "Enabled": false
            },
            {
                "Module": "CONTAINER",
                "Enabled": false
            },
            {
                "Module": "NET_SCAN",
                "Enabled": false
            }
        ],
        "OwnerAccountList": [
            {
                "AppID": 1302114615,
                "Uin": "100011132179",
                "NickName": "多账号-成员一",
                "CloudType": 0,
                "ManageAllMembers": true
            }
        ],
        "RequestId": "7c2d5a63-4b8e-4d0f-a1c9-2f6e8b0d41a7"
    }
}
```

**Example 3: 订单账号已退出集团时的查询回显**

已保存配置的订单账号退出集团，自动共享暂停执行，原配置照常回显，需重新选择订单账号后保存

Input: 

```
tccli csip DescribeOrganizationAutoShareConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "Enabled": true,
        "OwnerAppID": 1302114616,
        "OwnerInvalidReason": "OWNER_LEFT_ORGANIZATION",
        "OwnerManageAllMembers": false,
        "AccountScope": "ALL",
        "ModuleList": [
            {
                "Module": "DNS",
                "Enabled": false
            },
            {
                "Module": "DSPM",
                "Enabled": false
            },
            {
                "Module": "AKSK",
                "Enabled": false
            },
            {
                "Module": "CSPM",
                "Enabled": true
            },
            {
                "Module": "SDL",
                "Enabled": false
            },
            {
                "Module": "CWP",
                "Enabled": false
            },
            {
                "Module": "IMAGE_SCAN",
                "Enabled": true
            },
            {
                "Module": "CONTAINER",
                "Enabled": false
            },
            {
                "Module": "NET_SCAN",
                "Enabled": false
            }
        ],
        "OwnerAccountList": [
            {
                "AppID": 1302114615,
                "Uin": "100011132179",
                "NickName": "多账号-成员一",
                "CloudType": 0,
                "ManageAllMembers": true
            }
        ],
        "RequestId": "5d1f8c2a-9e3b-4a6d-b7c0-1e2f3a4b5c6d"
    }
}
```

**Example 4: 订单账号仅管理部分成员时的查询回显**

已保存的订单账号为仅管理部分成员的委派管理员：配置照常回显，OwnerManageAllMembers 为 false，候选列表中该账号 ManageAllMembers 为 false，再次保存前需改选可管理全部成员的订单账号

Input: 

```
tccli csip DescribeOrganizationAutoShareConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "Enabled": true,
        "OwnerAppID": 1302114616,
        "OwnerInvalidReason": "",
        "OwnerManageAllMembers": false,
        "AccountScope": "ADMIN",
        "ModuleList": [
            {
                "Module": "DNS",
                "Enabled": false
            },
            {
                "Module": "DSPM",
                "Enabled": false
            },
            {
                "Module": "AKSK",
                "Enabled": true
            },
            {
                "Module": "CSPM",
                "Enabled": true
            },
            {
                "Module": "SDL",
                "Enabled": true
            },
            {
                "Module": "CWP",
                "Enabled": false
            },
            {
                "Module": "IMAGE_SCAN",
                "Enabled": false
            },
            {
                "Module": "CONTAINER",
                "Enabled": false
            },
            {
                "Module": "NET_SCAN",
                "Enabled": false
            }
        ],
        "OwnerAccountList": [
            {
                "AppID": 1302114615,
                "Uin": "100011132179",
                "NickName": "多账号-成员一",
                "CloudType": 0,
                "ManageAllMembers": true
            },
            {
                "AppID": 1302114616,
                "Uin": "100011132180",
                "NickName": "多账号-成员二",
                "CloudType": 0,
                "ManageAllMembers": false
            }
        ],
        "RequestId": "5b1c9e27-8d3a-4f6b-9c2e-1a7d4e0f8b35"
    }
}
```

