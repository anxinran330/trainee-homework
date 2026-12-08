#!/bin/bash
count=$(find . -type f -name "*.txt" | wc -l)
echo "当前共有 $count 个 .txt 文件"
