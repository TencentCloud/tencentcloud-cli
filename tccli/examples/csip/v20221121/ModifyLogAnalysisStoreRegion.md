**Example 1: ModifyLogAnalysisStoreRegion-test1**



Input: 

```
tccli csip ModifyLogAnalysisStoreRegion --cli-unfold-argument  \
    --StoreRegion ap-guangzhou \
    --CleanHistoryLog True
```

Output: 
```
{
    "Response": {
        "RequestId": "5f1b1dd7-98a4-4975-931e-f48dad50d8e0"
    }
}
```

**Example 2: ModifyLogAnalysisStoreRegion-test2**



Input: 

```
tccli csip ModifyLogAnalysisStoreRegion --cli-unfold-argument  \
    --StoreRegion ap-shanghai \
    --CleanHistoryLog True
```

Output: 
```
{
    "Response": {
        "CleanHistoryLog": false,
        "RequestId": "7baad3d9-12d4-4e41-89b2-d7dd05a398cd"
    }
}
```

