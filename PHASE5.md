# v1.2.0 Phase 5 · 开发预览

请在本地独立目录解压 Full 包，保留目录层级。包内含 91 条知识、完整当前快照、检索程序和技能。模型另行获取。生成英文需由本地写作助手提供，未完成独立新稿盲测。只写文章请使用稳定版。

在已准备好 Python 3.12 的虚拟环境中，从解压根目录运行以下命令。

~~~powershell
python -m pip install -r v1.2.0-research/phase3/requirements.txt
python -B -X utf8 v1.2.0-research/phase3/encoder.py fetch
python -B -X utf8 v1.2.0-research/phase2/verify.py
python -B -X utf8 v1.2.0-research/phase3/rag.py build
python -B -X utf8 v1.2.0-research/phase3/test_phase3.py
~~~

宿主加载 v1.2.0-research/phase5/ge-lab-writing，按[接口说明](https://github.com/BadGuy-hang/ge-labwriting/tree/v1.2.0-phase.5#api)连接 adaptive.py。完整历史资料、评测和训练脚本请使用带 Git LFS 的仓库克隆。不要把含私有来源的快照送入外部模型。
