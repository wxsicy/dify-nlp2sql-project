# DSL 目录

将从 Dify 导出的 DSL YAML 文件放到此目录。

## 如何导出 DSL

1. 打开 Dify 平台，进入你的应用
2. 点击右上角的「...」更多菜单
3. 选择「Export DSL」或「导出 DSL」
4. 下载的 `.yml` 文件放到此目录，命名为 `workflow.yml`

## 多个工作流？

如果你的项目包含多个工作流，可以这样组织：

```
dsl/
├── main_workflow.yml        # 主工作流
├── sub_workflow_1.yml       # 子工作流 1
└── sub_workflow_2.yml       # 子工作流 2
```
