**Example 1: 更新serverless数据接入**

更新serverless数据接入

Input: 

```
tccli es UpdateServerlessDi --cli-unfold-argument  \
    --DiId diid-xx \
    --DiSourceCvm.VpcId vpc-xx \
    --DiSourceCvm.CvmIds ins-xx \
    --DiSourceCvm.LogPaths /data \
    --DiSourceTke.VpcId vpc-xx \
    --DiSourceTke.TkeId tke-xx \
    --DiSinkServerless.ServerlessId index-xx
```

Output: 
```
{
    "Response": {
        "RequestId": "xx-xx-xx"
    }
}
```

