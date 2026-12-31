**Example 1: 批量删除设备**

批量删除设备

Input: 

```
tccli iotexplorer DeleteDevices --cli-unfold-argument  \
    --DevicesItems.0.ProductId 4AHM***89Y \
    --DevicesItems.0.DeviceName dev01
```

Output: 
```
{
    "Response": {
        "ResultCode": "",
        "ResultMessage": "",
        "RequestId": "6a9b4b98-2eb5-4508-be6a-d505d79b592d"
    }
}
```

