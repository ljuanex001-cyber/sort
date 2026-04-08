# sort

最小化归并排序示例仓库，包含两个等价实现：

- `merge_sort.py`
- `merge_sort2.py`

两个文件都包含以下核心逻辑：

- `split_array(arr)`: 将数组按中点分成左右两半（分区/分割逻辑）
- `merge_sort(arr)`: 递归排序
- `merge(left, right)`: 合并两个有序数组