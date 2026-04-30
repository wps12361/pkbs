# PDF 导入流水线

> PDF → 拆页 → MinerU API → LLM 清洗 → Raw 层

## 流程

1. PDF 拆分（pikepdf，每批 ≤50 页）
2. MinerU submit_batch 异步提交
3. 轮询等待 state='done'
4. 验证（交叉校验图片数量）
5. 清洗（修断行、补图片引用、去噪音）
6. 存入 Raw 层（永不修改）

## 核心原则

禁止假设，强制交叉校验：
- 等 state='done' 后才获取结果
- 检查 images 数量（首次轮询可能为 0）
- 验证 r.images 数组实际长度
- 抽查样本做完整性检查

## 目录约定

Raw 层下按领域分层：books/、articles/、tools/，每书配 _images/ 子目录。
