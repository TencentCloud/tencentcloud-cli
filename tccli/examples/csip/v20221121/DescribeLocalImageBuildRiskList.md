**Example 1: 查询本地镜像构建指令风险列表**



Input: 

```
tccli csip DescribeLocalImageBuildRiskList --cli-unfold-argument  \
    --Filter.Filters.0.Name ImageId \
    --Filter.Filters.0.OperatorType 7 \
    --Filter.Filters.0.Values 1089008 \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "BuildRiskList": [
            {
                "AffectedLocalImageCount": 1,
                "Description": "应用程序代码中不应硬编码密码或密钥。覆盖三类：① 明文口令——变量名含 PASSWORD / PASSWD / PWD / PASS / PASSPHRASE；② 云 API 密钥——AWS AKIA、腾讯云 SecretId、阿里云 AccessKeyId、SECRET_KEY 等；③ 含内联凭据的连接串与 PEM 私钥块。变量名是弱特征：PWD 类变量值为连接串时应按内嵌凭据处理。整改：口令与密钥走密钥管理服务或构建期 ARG；连接串迁至配置中心；私钥改为挂载。",
                "FirstFoundTime": "2026-11-26T11:45:08+08:00",
                "Id": 673,
                "ImageId": 1089008,
                "Instruction": "ENV PWD=postgresql://1.1.1.1:xxx@yyy",
                "LatestFoundTime": "2026-11-30T22:05:09+08:00",
                "Level": "HIGH",
                "OwnerAccountName": "管****************t",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "RuleId": 1,
                "RuleName": "代码应避免硬编码密码和密钥"
            }
        ],
        "TotalCount": 3,
        "RequestId": "d615ce76-57f2-4ad5-ac62-28cac7c14857"
    }
}
```

