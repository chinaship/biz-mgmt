#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Combined runner: Generate ALL 21 templates + implementation plan
Run: python combined_generator.py
"""
import subprocess, sys, os

PYTHON = r"C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))

scripts = [
    ("Templates 01-11 (入职+合同)", "generate_templates.py"),
    ("Templates 12-21 (续签+解除+调岗+通用)", "generate_templates_12_21.py"),
    ("实施计划书", "generate_implementation_plan.py"),
]

print("=" * 60)
print("东南股份 — 员工入职与合同管理系统")
print("全量文档生成器")
print("=" * 60)

all_ok = True
for label, script in scripts:
    path = os.path.join(SCRIPTS_DIR, script)
    print(f"\n[{label}]")
    print(f"  Running: {script}")
    result = subprocess.run([PYTHON, path], capture_output=True, text=True, cwd=SCRIPTS_DIR)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(f"  FAILED (code {result.returncode})")
        print(result.stderr[:500])
        all_ok = False

print("=" * 60)
if all_ok:
    print("所有文档生成完成！")
    pdf_dir = os.path.join(SCRIPTS_DIR, "output", "pdf", "templates")
    files = [f for f in os.listdir(pdf_dir) if f.endswith(".pdf")]
    print(f"  - {len(files)} 份模板在: {pdf_dir}")
    plan = os.path.join(SCRIPTS_DIR, "output", "pdf", "实施计划书.pdf")
    if os.path.exists(plan):
        print(f"  - 实施计划书: {plan}")
else:
    print("部分文档生成失败，请检查错误信息。")
