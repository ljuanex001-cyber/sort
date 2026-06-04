# sort

这个仓库包含两个等价的归并排序示例：`merge_sort.py` 和 `merge_sort2.py`。

## 归并排序流程

- 分：`split_array(arr)` 将数组按中点拆成左右两部分。
- 治：分别递归排序左右两部分。
- 合：`merge(left, right)` 合并两个有序数组。

## 运行

```bash
python3 merge_sort.py
python3 merge_sort2.py
```
