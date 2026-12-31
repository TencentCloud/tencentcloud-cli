**Example 1: 查询编辑后结果**



Input: 

```
tccli live DescribeAvatarEditingSwitchResult --cli-unfold-argument  \
    --ChannelId live_editing_s3_test \
    --SwitchId 06a30c4e-f505-49c5-a609-ce1bc05f28f5
```

Output: 
```
{
    "Response": {
        "ChannelId": "live_editing_s3_test",
        "Code": "",
        "ConnId": "1",
        "FinishTime": "1797680609785",
        "LiveId": "1031835427209744384",
        "Message": "",
        "SeqId": "7",
        "Status": "success",
        "SubmitTime": "",
        "SwitchId": "06a30c4e-f505-49c5-a609-ce1bc05f28f5",
        "RequestId": "45c781c8-81ae-4224-91ee-10e5cc8650de"
    }
}
```

