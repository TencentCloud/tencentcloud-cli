**Example 1: 获取性能评测结果下载链接**



Input: 

```
tccli tione DescribePerformanceEvaluationOutputs --cli-unfold-argument  \
    --TiProjectId 0 \
    --TaskId eval-pc11e3odn0tj4
```

Output: 
```
{
    "Response": {
        "EvaluationCosUrl": "https://ti-llm-evaluation-sh-1256580188.cos.ap-shanghai.myqcloud.com/outputs/perfeval/81/100030513581/4/eval-pc11e3odn0tj4/predictions.zip?x-cos-security-token=F6gHbf54urE82hfs8a7Iqu1jluKOlltace8aaf3e2627f1e5527c75764f1896f1C8TMyCyhM4eb9T2Mc19elez37vONijDFrFFz5BamI0jgcxMTKZff8UTD1iAKH-EJnlTKHoXM7uAyX0CHPd7Kqwvuw1G8MImX41tXDkFJWfiFRyHa88mZwMSSHPMBsBI1hm-mSNXsABG6xQ8gH9DJw2RaF2LyPzVtMrG-xrzbyyqvrOopnH-I4z0y3Ga__Z736rM4gjjmCX4XHsSDSZWMeDvep6Jqi5hV0TO431yhsvsTNmAZtGqHppR7-yFTQHNGliZo2X9z6jiB_rBLFCnCctJiEPJtlvJjt3CNe3ar-ChEPg-rGYTUjH8hbAySoRZp3-NmqYCanD_vNTERvHzF0qEQTmWKEZRDPEjz5uozFmWcq3rbwSWUpkn_DEB3VIjs&q-sign-algorithm=sha1&q-ak=AKIDwkZU_CEpBoxk0tflqKdBRn6McC1aa3M7G_VLWwuNesWBF3b0Q8YOIZD64Q719RRV&q-sign-time=1779090529%3B1779090589&q-key-time=1779090529%3B1779090589&q-header-list=host&q-url-param-list=x-cos-security-token&q-signature=1c54be28b58b7878c7c1e9a1f928ac2f86ebc678",
        "Name": "直接-cos_copy-并发_copy",
        "RequestId": "1aa6b474-5720-4752-9b1a-88efb6fd26f5"
    }
}
```

