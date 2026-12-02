**Example 1: ExportSemanticModel**



Input: 

```
tccli databuddy ExportSemanticModel --cli-unfold-argument  \
    --WorkspaceId 17697410068842890 \
    --DimensionId 11319
```

Output: 
```
{
    "Response": {
        "Data": {
            "AssetName": "nq_dim1_wushan",
            "AssetType": "DIMENSION",
            "YamlContent": "version: 1.0\ndimensions:\n  - name: nq_dim1_wushan\n    label:\n      - nq_dim1_wushan\n    description: ''\n    source: c4.wedata_dev.customer2\n    col_name: birthdate\n    type: TIME\n    type_param:\n      time_precision: DAY\n"
        },
        "RequestId": "e993da45-c542-4894-b361-807ef7f448aa"
    }
}
```

