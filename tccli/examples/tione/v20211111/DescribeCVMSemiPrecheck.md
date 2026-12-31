**Example 1: 在纳管CVM节点前，检查CVM节点的配置是否符合纳管要求**



Input: 

```
tccli tione DescribeCVMSemiPrecheck --cli-unfold-argument  \
    --ResourceGroupId rsg-mfbn6j2x \
    --CVMInstanceIds ins-hsrsaxfo
```

Output: 
```
{
    "Response": {
        "RequestId": "f079a5c8-ef79-4c03-a05e-9279a5497458",
        "Result": []
    }
}
```

