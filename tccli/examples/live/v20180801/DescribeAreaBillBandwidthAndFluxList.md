**Example 1: 请求示例**



Input: 

```
tccli live DescribeAreaBillBandwidthAndFluxList --cli-unfold-argument  \
    --EndTime 2019-02-01T00:10:00+08:00 \
    --StartTime 2019-02-01 T00:00:00+08:00 \
    --PlayDomains 5000.playdomain.com
```

Output: 
```
{
    "Response": {
        "DataInfoList": [
            {
                "Name": "中东/非洲",
                "Countrys": [
                    {
                        "Name": "阿联酋",
                        "BandInfoList": [
                            {
                                "Bandwidth": 6.95,
                                "Flux": 260.7,
                                "PeakTime": "2020-09-09T00:00:00+08:00",
                                "Time": "2020-09-09T00:05:00+08:00"
                            },
                            {
                                "Bandwidth": 5.84,
                                "Flux": 219.09,
                                "PeakTime": "2020-09-09T00:05:00+08:00",
                                "Time": "2020-09-09T00:10:00+08:00"
                            }
                        ]
                    }
                ]
            }
        ],
        "RequestId": "dc270af1-b88b-4ca0-b57b-0883582e0927"
    }
}
```

