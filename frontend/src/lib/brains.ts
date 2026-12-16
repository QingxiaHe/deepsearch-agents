export type BrainId = "kitchcore" | "nutrimind";

export type ExampleIcon =
  | "search"
  | "db"
  | "kb"
  | "file"
  | "report"
  | "plan"
  | "analysis";

export interface BrainExample {
  tool: string;
  title: string;
  prompt: string;
  icon: ExampleIcon;
}

export interface BrainBrand {
  id: BrainId;
  name: string;
  code: string;
  kicker: string;
  role: string;
  tagline: string;
  scope: string;
  workspaceKicker: string;
  title: string;
  runLabel: string;
  idleLabel: string;
  newSessionLabel: string;
  composerPlaceholder: string;
  thinkingLabel: string;
  loaderLabel: string;
  assistantLabel: string;
  examples: BrainExample[];
}

export const BRAIN_LIST: BrainBrand[] = [
  {
    id: "kitchcore",
    name: "厨枢",
    code: "KitchCore",
    kicker: "KITCHCORE",
    role: "经营端业务大脑",
    tagline: "商家后厨经营中枢大脑，面向餐饮经营者",
    scope: "库存 · 配方 · 排餐 · 出餐调度 · 成本核算 · 经营分析 · 食材标签",
    workspaceKicker: "KITCHCORE WORKSPACE",
    title: "厨枢 · 后厨经营中枢",
    runLabel: "调度中",
    idleLabel: "待命",
    newSessionLabel: "新建经营任务",
    composerPlaceholder: "向厨枢 KitchCore 发送后厨经营任务...",
    thinkingLabel: "执行过程",
    loaderLabel: "正在调度",
    assistantLabel: "厨枢 KitchCore",
    examples: [
      {
        tool: "数据库查询工具",
        title: "库存排查",
        prompt:
          "请使用数据库查询工具，统计当前库存偏低的食材，按库存量升序列出食材名称、当前库存、所在仓库和建议补货量。",
        icon: "db"
      },
      {
        tool: "排餐调度",
        title: "明日午市备餐",
        prompt:
          "根据明天午市的预计出餐量和现有库存，帮我制定备餐与解冻计划，列出需要提前准备的食材、数量和出餐顺序建议。",
        icon: "plan"
      },
      {
        tool: "成本核算",
        title: "菜品毛利分析",
        prompt:
          "请查询销量前 5 的菜品及其食材成本、售价，核算单份毛利与毛利率，指出毛利率偏低、建议调整的菜品。",
        icon: "analysis"
      },
      {
        tool: "RAGFlow 知识库",
        title: "配方与 SOP 检索",
        prompt:
          "请使用 RAGFlow 助手，查询后厨知识库中招牌菜品的标准配方卡与出餐 SOP，整理成后厨可执行的操作要点。",
        icon: "kb"
      },
      {
        tool: "Markdown/PDF 工具",
        title: "经营分析报告",
        prompt:
          "请结合近期销售和库存数据输出一份经营分析，说明畅销与滞销菜品和库存风险，生成 Markdown 报告并转换成 PDF 保存到当前工作目录。",
        icon: "report"
      }
    ]
  },
  {
    id: "nutrimind",
    name: "膳思",
    code: "NutriMind",
    kicker: "NUTRIMIND",
    role: "C 端膳食业务大脑",
    tagline: "C 端用户膳食健康中枢大脑",
    scope: "个人配餐 · 膳食问答 · 饮食目标管理 · 饮食分析 · 饮食推荐",
    workspaceKicker: "NUTRIMIND WORKSPACE",
    title: "膳思 · 膳食健康中枢",
    runLabel: "生成中",
    idleLabel: "待命",
    newSessionLabel: "新建膳食咨询",
    composerPlaceholder: "向膳思 NutriMind 咨询膳食营养问题...",
    thinkingLabel: "执行过程",
    loaderLabel: "正在生成",
    assistantLabel: "膳思 NutriMind",
    examples: [
      {
        tool: "RAGFlow 知识库",
        title: "痛风饮食问答",
        prompt:
          "痛风人群日常饮食应该注意什么？请优先使用 RAGFlow 助手查询膳食知识库中的食养指南，并整理成容易执行的饮食建议。",
        icon: "kb"
      },
      {
        tool: "个人配餐",
        title: "一日控糖食谱",
        prompt:
          "我是久坐的上班族，想控制体重并稳住血糖，请帮我设计一份一日三餐食谱，说明食材用量和可替换方案。",
        icon: "plan"
      },
      {
        tool: "数据库查询工具",
        title: "饮食记录分析",
        prompt:
          "请使用数据库查询工具查看我最近的饮食记录，分析热量、蛋白质和膳食纤维摄入是否均衡，并给出调整建议。",
        icon: "analysis"
      },
      {
        tool: "饮食目标管理",
        title: "减重目标计划",
        prompt:
          "我想在 3 个月内减重 5 公斤，请帮我制定每周饮食目标和可执行的饮食计划。",
        icon: "file"
      },
      {
        tool: "Markdown/PDF 工具",
        title: "一周食谱报告",
        prompt:
          "请基于膳食知识库里的食养建议，整理一份家庭一周健康食谱，生成 Markdown 并转换成 PDF 保存到当前工作目录。",
        icon: "report"
      }
    ]
  }
];

export const BRAIN_BRANDS: Record<BrainId, BrainBrand> = {
  kitchcore: BRAIN_LIST[0],
  nutrimind: BRAIN_LIST[1]
};

export const DEFAULT_BRAIN: BrainId = "nutrimind";

const STORAGE_KEY = "business_brain";

export function getStoredBrain(): BrainId {
  try {
    const stored = window.localStorage.getItem(STORAGE_KEY);
    if (stored === "kitchcore" || stored === "nutrimind") {
      return stored;
    }
  } catch {
    // localStorage 不可用时回退到默认值
  }
  return DEFAULT_BRAIN;
}

export function storeBrain(brain: BrainId): void {
  try {
    window.localStorage.setItem(STORAGE_KEY, brain);
  } catch {
    // 忽略存储失败，不影响本次会话使用
  }
}
