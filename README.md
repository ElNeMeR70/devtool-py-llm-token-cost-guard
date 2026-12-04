# devtool-py-llm-token-cost-guard — LLM Prompt Token Estimator, Context Slicer & Multi-Model Cost Guard

> Estimates subword tokens accurately without heavy dependencies, compares API pricing across frontier/flash models, and slices large files cleanly within token budgets.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Estimates subword tokens accurately without heavy dependencies, compares API pricing across frontier/flash models, and slices large files cleanly within token budgets.

**AR (حاسبة التوكنز وتكلفة نماذج الذكاء الاصطناعي ومقسم السياق الذكي):** يحسب استهلاك التوكنز والتكلفة المالية لمختلف نماذج الذكاء الاصطناعي ويقسم الملفات الضخمة ضمن ميزانية السياق.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-llm-token-cost-guard.git
cd devtool-py-llm-token-cost-guard
python core.py prompt.md --out-tokens 1000
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-llm-token-cost-guard)
