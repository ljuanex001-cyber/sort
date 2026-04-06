# sort

这个仓库提供两个等价的归并排序实现：`merge_sort.py` 与 `merge_sort2.py`。

## 关键点

- 使用分治思想：**分**（split）-> **治**（递归排序）-> **合**（merge）
- 提供独立的 `split_array(arr)` 函数，显式表达“分”的逻辑
- 可直接运行脚本查看内置测试输出

## 运行

```bash
python3 merge_sort.py
python3 merge_sort2.py
```