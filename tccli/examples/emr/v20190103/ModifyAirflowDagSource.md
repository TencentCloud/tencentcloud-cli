**Example 1: 更改airflow dag目录源**



Input: 

```
tccli emr ModifyAirflowDagSource --cli-unfold-argument  \
    --InstanceId emr-1ul1bzg8 \
    --DagSource.Enabled True \
    --DagSource.Type GIT \
    --DagSource.Git.RepositoryUrl https://github.com/a.git \
    --DagSource.Git.Ref master \
    --DagSource.Git.Directory dags \
    --Credential.Username cayo \
    --Credential.Token password
```

Output: 
```
{
    "Response": {
        "RequestId": "f611e882-410e-4b85-91e0-4251b7b88ff2"
    }
}
```

