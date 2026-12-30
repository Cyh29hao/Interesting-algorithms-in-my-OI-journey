# Interesting Algorithms in My OI Journey

记录了一些以前打 OI 时写过的东西，主要是学过的有意思的算法。

那个时候还没有 AI coding 这一说，这些都是用 C++ 手写的。

**致敬古法编程。** 原代码按历史状态保留；2026 年的整理仅补导航和测试，不冒充过去的编程记录。

## 从哪里读

| 文件 | 算法 | 阅读线索 |
| --- | --- | --- |
| [modui.cpp](modui.cpp) | 莫队算法（Mo's algorithm） | 离线分块排序，移动左右指针，维护区间内各值出现次数的平方和。 |
| [shulianpoufen.cpp](shulianpoufen.cpp) | 树链剖分（Heavy-light decomposition） | 两次 DFS、重链与轻链、带懒标记的线段树，支持路径和子树的加法与求和。 |
| [wangluoliu.cpp](wangluoliu.cpp) | Dinic 最大流 | BFS 分层，DFS 增广，反向残量边。 |
| [9.24(Summary).cpp](9.24%28Summary%29.cpp) | 当时的综合模板笔记 | 包含并查集、FHQ Treap、线段树、最短路、LCA、矩阵等草稿。保留历史原样；这份汇总目前不能整体编译。 |

## 可运行的三个独立例子

需要 GNU C++17 编译器（使用了 `bits/stdc++.h`）和 Python 3。

```sh
python verify_examples.py
```

测试器在临时目录编译三个独立程序，用固定随机种子生成小规模输入，再与简单独立算法比较：

- 莫队：逐个查询直接计数，共 40 组数组。
- Dinic：枚举源汇割计算最小割，共 40 组小图。
- 树链剖分：直接维护树上每个点值，共 40 组随机树，每组包含路径和子树操作。

2026-12-30 整理时，上述 **120 组小规模回归全部通过**。测试只覆盖较小规模和正常输入，未验证原模板的所有边界与最大数据范围。综合模板笔记未纳入通过数量。

### 历史模板的注意事项

- 综合笔记 `9.24(Summary).cpp` 存在成员名重定义、表达式多余括号和不完整模板等编译错误，作为练习档案阅读即可。
- 树链剖分源代码使用 `#define int long long`，但若干 `printf` 仍采用 `%d`。GCC 的格式检查对此发出警告。在复用时应将对应输出格式改为 `%lld`，再检查大数与边界输入。
- 网络流使用定长边数组并为每条输入边存储正反两条残量边，迁移到新题目时要重新核对边数上限。

这些问题不改写当年原稿；新项目应据此另行验证。

也可以直接编译某个例子，例如：

```sh
g++ -std=c++17 -O2 modui.cpp -o modui
```

## English

An archive of handwritten competitive-programming exercises from before AI-assisted coding. The standalone examples cover Mo's algorithm, heavy-light decomposition, and Dinic's max-flow algorithm. The original source files remain unchanged. The new deterministic regression script checks the three standalone examples against small reference computations.
