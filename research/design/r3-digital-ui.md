# 调研 R3：数字产品 · UI · 交互 · 动效 · 数据可视化

我们日常的产出主要是：网页看板、开发工具界面、宣传页面、数据图表。请调研数字设计领域公认顶级的人物、团队和设计系统：

**设计系统与规范**
- Apple Human Interface Guidelines（层级、留白、动效、SF 字体）
- Google Material Design 3（色彩系统 dynamic color、动效 easing/duration token）
- IBM Carbon、Shopify Polaris、GitHub Primer、Radix / shadcn —— 挑最有借鉴价值的 2~3 个

**人物与方法论**
- Refactoring UI（Adam Wathan & Steve Schoger）：间距尺度、色彩、层级、阴影的具体技巧
- Edward Tufte：数据墨水比、小多图、去除 chartjunk
- Don Norman：可供性、反馈、心智模型
- Bret Victor：即时反馈、可探索的解释（Explorable Explanations）
- Laws of UX（Jon Yablonski）：Fitts、Hick、Jakob、Miller 等定律的界面落地
- Rauno Freiberg、Emil Kowalski、Josh W. Comeau：交互细节与网页动效工艺（spring 动画、时长、easing）

**当代顶级产品的视觉风格**
- Linear、Stripe、Vercel、Arc / The Browser Company、Things 3、Teenage Engineering 的界面
  —— 它们为什么看起来「高级」？拆解成：字体、灰阶、强调色用量、圆角、阴影、密度、微交互

**专项硬规则**（单独一节，要具体数字）
- 间距尺度（4/8pt 体系）、字号阶梯（modular scale）
- 颜色：OKLCH / 感知均匀色彩、对比度（WCAG 2.2 AA 4.5:1，APCA）、暗色模式的做法
- 动效：常见交互的推荐时长（ms）、easing 曲线、什么时候不该动（prefers-reduced-motion）
- 图表：何时用哪种图、配色、标注

**不要修改仓库里任何文件**，只输出调研报告。
