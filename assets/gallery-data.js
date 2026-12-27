/* Curated visual atlas data — image files live in assets/img/ */
(() => {
  const U = "https://unsplash.com/license";
  const unsplash = id => ({ source: "Unsplash", license: "Unsplash License", licenseUrl: U, photo: id });

  const layerImages = {
    intent: "two-players.webp",
    input: "controller-purple.webp",
    feedback: "controller-neon.webp",
    state: "game-over.webp",
    rules: "chess.webp",
    learning: "retro.webp",
    ui: "vr-dashboard.webp",
    space: "vr-player.webp",
    timing: "hourglass.webp",
    evaluation: "analytics.webp"
  };

  const caseImages = {
    "c-genshin": "ps5.webp",
    "c-tlou": "headphones.webp",
    "c-forza": "racing.webp",
    "c-splatoon": "dualsense.webp",
    "c-amnesia": "tv-room.webp",
    "c-lol": "esports.webp",
    "c-openra": "monitors.webp",
    "c-access": "adaptive.jpg"
  };

  const loopImages = [
    { file: "two-players.webp", alt: "两个人拿着手柄，在电视前合作游戏", caption: "两个人，一块屏幕，同一个目标。" },
    { file: "arcade.webp", alt: "霓虹灯下的街机厅", caption: "在霓虹与噪声里，找到值得靠近的东西。" },
    { file: "chess.webp", alt: "棋盘上排列的棋子", caption: "先看代价，再做选择。" },
    { file: "controller-purple.webp", alt: "紫色背景上的白色游戏手柄", caption: "动作，不必绑定在某一个按键上。" },
    { file: "fans.webp", alt: "机箱里运转的散热风扇", caption: "系统正在检查、校验与提交。" },
    { file: "headphones.webp", alt: "深色背景上的头戴式耳机", caption: "结果以看得见、听得见的方式回来。" },
    { file: "racing.webp", alt: "玩家在电视前用手柄玩赛车游戏", caption: "世界变了，下一步已经出现。" }
  ];

  const gallery = [
    { slug: "controller-dark", file: "controller-dark.webp", cat: "输入", title: "暗处的控制器", caption: "按下之前，先分清逻辑动作与物理设备。", ratio: "3 / 2", related: "layer-input", photo: "photo-1552820728-8b83bb6b773f" },
    { slug: "controller-neon", file: "controller-neon.webp", cat: "反馈", title: "霓虹脉冲", caption: "反馈可以很响，但关键结果必须清晰。", ratio: "3 / 2", related: "layer-feedback", photo: "photo-1612287230202-1ff1d85d1bdf" },
    { slug: "controller-purple", file: "controller-purple.webp", cat: "输入", title: "一支手柄，多种映射", caption: "同一个逻辑动作，可以落在不同设备上。", ratio: "3 / 2", related: "layer-input", photo: "photo-1580234811497-9df7fd2f357e" },
    { slug: "controller-classic", file: "controller-classic.webp", cat: "输入", title: "经典布局", caption: "习惯，是玩家最强的操作心智模型。", ratio: "4 / 5", related: "layer-input", photo: "photo-1592840496694-26d035b52b48" },
    { slug: "dualsense", file: "dualsense.webp", cat: "反馈", title: "颜色与按键", caption: "重要信息，不靠单一颜色或单一通道。", ratio: "3 / 2", related: "pattern-p-cue", photo: "photo-1611996575749-79a3a250f948" },
    { slug: "ps5", file: "ps5.webp", cat: "现场", title: "客厅主机", caption: "换设备、改键之后，提示图标要一起换。", ratio: "3 / 2", related: "layer-input", photo: "photo-1606144042614-b2417e99c4e3" },
    { slug: "xbox", file: "xbox.webp", cat: "输入", title: "共享的客厅", caption: "设备是入口，动作才是共同语言。", ratio: "16 / 10", related: "layer-input", photo: "photo-1605901309584-818e25960a8f" },
    { slug: "adaptive", file: "adaptive.jpg", cat: "输入", title: "为更多人设计", caption: "让不同的手，都能发出同一种意图。", ratio: "3 / 2", related: "case-c-access", credit: { source: "Wikimedia Commons", author: "Geni", license: "CC BY-SA 4.0", licenseUrl: "https://creativecommons.org/licenses/by-sa/4.0/", url: "https://commons.wikimedia.org/wiki/File:Xbox_Adaptive_Controller_V%26A.JPG" } },
    { slug: "esports", file: "esports.webp", cat: "节奏", title: "毫秒之间", caption: "高密度输入下，反馈必须给清晰让路。", ratio: "3 / 2", related: "layer-timing", photo: "photo-1542751371-adc38448a05e" },
    { slug: "arena", file: "arena.webp", cat: "节奏", title: "赛场压力", caption: "压力会放大每一个模糊的提示。", ratio: "3 / 2", related: "layer-evaluation", photo: "photo-1560253023-3ec5d502959f" },
    { slug: "two-players", file: "two-players.webp", cat: "现场", title: "一起学会", caption: "在情境里练习，比读说明书更有效。", ratio: "3 / 2", related: "layer-learning", photo: "photo-1493711662062-fa541adb3fc8" },
    { slug: "game-over", file: "game-over.webp", cat: "反馈", title: "未知不等于失败", caption: "超时只是没有结论，不代表没有发生。", ratio: "4 / 3", related: "pattern-p-reconcile", photo: "photo-1579373903781-fd5c0c30c4cd" },
    { slug: "keyboard-red", file: "keyboard-red.webp", cat: "输入", title: "改键之后", caption: "行为、图标与提示，要一起更新。", ratio: "3 / 2", related: "pattern-p-mapping", photo: "photo-1548484352-ea579e5233a8" },
    { slug: "keyboard-rgb", file: "keyboard-rgb.webp", cat: "界面", title: "背光层级", caption: "常驻信息与临时提示，不该同时争抢注意力。", ratio: "3 / 2", related: "layer-ui", photo: "photo-1538481199705-c710c4e965fc" },
    { slug: "keys", file: "keys.webp", cat: "输入", title: "物理按键", caption: "先列逻辑动作，再写设备映射。", ratio: "3 / 2", related: "layer-input", photo: "photo-1547394765-185e1e68f34e" },
    { slug: "fans", file: "fans.webp", cat: "反馈", title: "系统在运转", caption: "让玩家看见「正在处理」，而不是假装完成。", ratio: "3 / 4", related: "pattern-p-pending", photo: "photo-1587202372775-e229f172b9d7" },
    { slug: "retro", file: "retro.webp", cat: "现场", title: "旧设备，新问题", caption: "好的交互原则，不会随着设备过时。", ratio: "3 / 2", related: "layer-learning", photo: "photo-1550745165-9bc0b252726f" },
    { slug: "arcade", file: "arcade.webp", cat: "空间", title: "街机厅", caption: "光、声与位置，都在争夺玩家的注意力。", ratio: "3 / 2", related: "layer-space", photo: "photo-1511882150382-421056c89033" },
    { slug: "tv-room", file: "tv-room.webp", cat: "空间", title: "黑暗里的屏幕", caption: "高对比与可调提示，是体验的一部分。", ratio: "4 / 3", related: "case-c-tlou", photo: "photo-1593305841991-05c297ba4575" },
    { slug: "vr-player", file: "vr-player.webp", cat: "空间", title: "进入画面", caption: "当镜头与身体绑定，方向感需要重新设计。", ratio: "4 / 5", related: "layer-space", photo: "photo-1593508512255-86ab42a8e620" },
    { slug: "vr-dashboard", file: "vr-dashboard.webp", cat: "界面", title: "信息浮层", caption: "界面只承载「现在要决定」的信息。", ratio: "3 / 2", related: "layer-ui", photo: "photo-1592478411213-6153e4ebc07d" },
    { slug: "racing", file: "racing.webp", cat: "节奏", title: "速度与通知", caption: "输入窗口、阅读时间与表现运动，要分开调。", ratio: "3 / 2", related: "case-c-forza", photo: "photo-1600861194942-f883de0dfe96" },
    { slug: "monitors", file: "monitors.webp", cat: "空间", title: "三块屏幕", caption: "常驻信息、临时提示与详情面板，各司其职。", ratio: "4 / 3", related: "layer-ui", photo: "photo-1591370874773-6702e8f12fd8" },
    { slug: "headphones", file: "headphones.webp", cat: "反馈", title: "听觉线索", caption: "关键信息，不只靠一种感官。", ratio: "4 / 5", related: "case-c-tlou", photo: "photo-1618366712010-f4ae9c647dcb" },
    { slug: "chess", file: "chess.webp", cat: "方法", title: "规则与代价", caption: "高代价操作，要在确认前说清楚。", ratio: "3 / 2", related: "layer-rules", photo: "photo-1529699211952-734e80c4d42b" },
    { slug: "wireframe", file: "wireframe.webp", cat: "方法", title: "先画出来", caption: "焦点与返回，比装饰更早决定体验。", ratio: "3 / 2", related: "pattern-p-focus", photo: "photo-1531403009284-440f080d1e12" },
    { slug: "analytics", file: "analytics.webp", cat: "方法", title: "用证据验收", caption: "任务、分母、错误与恢复，一个都不能少。", ratio: "3 / 2", related: "layer-evaluation", photo: "photo-1551288049-bebda4e38f71" },
    { slug: "hourglass", file: "hourglass.webp", cat: "节奏", title: "时机", caption: "早按、晚按、持续按住，是三种不同输入。", ratio: "3 / 2", related: "pattern-p-window", photo: "photo-1501139083538-0139583c060f" },
    { slug: "phone-ui", file: "phone-ui.webp", cat: "界面", title: "掌上的界面", caption: "小屏更需要可预测的层级与返回。", ratio: "1 / 1", related: "layer-ui", photo: "photo-1545235617-9465d2a55698" },
    { slug: "arena-room", file: "arena-room.webp", cat: "空间", title: "沉浸的房间", caption: "环境本身，就是界面的一部分。", ratio: "3 / 2", related: "layer-space", photo: "photo-1511512578047-dfb367046420" }
  ].map(item => ({ ...item, credit: item.credit || unsplash(item.photo) }));

  const galleryCats = ["输入", "界面", "空间", "反馈", "节奏", "方法", "现场"];

  globalThis.ATLAS_VISUAL = { layerImages, caseImages, loopImages, gallery, galleryCats };
})();
