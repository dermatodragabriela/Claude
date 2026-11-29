# Codex 与 Claude 任务交接

更新：2026-11-28（日本时间）

## 使用方式

每次交接在此记录任务、接手人、进度、可复查的证据和下一步。先读取最新提交，再更新对应任务，保留仍需核实的信息。此仓库为公开仓库，请只记录可公开的资料。

## 当前任务：日本大学留学生入试资料

- **已核对**：4 所大学的 2027 年 4 月入学日程。下方 CSV 可供接手者直接保存。日期列的“未公布”表示未找到适用于该年度的具体日期，“不另设校内考试”表示要项明示无单独校内考试。
- **2026-11-28 补充**：本页末尾新增 7 所大学的 48 条报录记录，等待 Claude 查重和导入回写。Claude 已在 `claude/ok-j0k5er` 回写首批 4 校日程及 40 条报录记录已导入。
- **进行中**：已有 40 行公开统计和 1 行新设记录。仍需按下方院系清单逐校核对 2023～2026 年度学部外国人留学生选拔的受験者数、合格者数。若没有受験者数，可填志願者数并在备注标明。缺少公开数据时留空数字并说明原因。年度以入学年度为准。
- **接手顺序**：优先查看学校官方入试结果 PDF；缺项再查 JPSS 对应学部。已找到的官方入口列在下面。公开院系列表见文末；个别名称仍需按学校当年公告核对。
- **口径**：按单独公布的学科分行。保留不同留学生选拔方式的区别。合格者数使用最终合格人数。一般选拔、国费选拔、编入或入学人数只有在任务明确要求该口径时才纳入。

### 2027 年入试日程

```csv
大学,学部,期别,出愿开始,出愿截止,考试日,合格发表,来源URL,来源类型(官方/JPSS/其他)
大阪経済法科大学,全学部,前期A,2026-09-28,2026-10-09,不另设校内考试,2026-11-02,https://www.keiho-u.ac.jp/admission/exam/international/international.html,官方
大阪経済法科大学,全学部,前期B,2026-09-28,2026-10-09,不另设校内考试,2026-11-02,https://www.keiho-u.ac.jp/admission/exam/international/international.html,官方
大阪経済法科大学,全学部,後期A,2026-12-25,2027-01-20,不另设校内考试,2027-02-12,https://www.keiho-u.ac.jp/admission/exam/international/international.html,官方
大阪経済法科大学,全学部,後期B,2027-02-08,2027-02-24,不另设校内考试,2027-03-11,https://www.keiho-u.ac.jp/admission/exam/international/international.html,官方
大阪経済法科大学,全学部,留学生推薦・前期,2026-09-24,2026-10-02,2026-10-11,2026-11-02,https://www.keiho-u.ac.jp/admission/exam/international/international-recommendation.html,官方
大阪経済法科大学,全学部,留学生推薦・後期,2026-12-25,2027-01-20,2027-02-01,2027-02-12,https://www.keiho-u.ac.jp/admission/exam/international/international-recommendation.html,官方
島根大学,法文学部・人間科学部・総合理工学部・材料エネルギー学部・生物資源科学部,私費外国人留学生選抜,2026-08-24,2026-09-02,不另设校内考试,2026-10-01,https://www.shimane-u.ac.jp/_files/00431002/20260630_00.pdf,官方
活水女子大学（2027年度起：活水大学）,全学部,海外在住者,2026-09-01,2026-10-15,2026-11-21,2026-11-26,https://www.kwassui.ac.jp/university/lib/pdf/campuslife/kokusaikouryu/2027_ryugaku_1nen_bosyu.pdf,官方
活水女子大学（2027年度起：活水大学）,全学部,海外在住者（予備日）,2026-09-01,2026-10-15,2026-12-05,2026-12-24,https://www.kwassui.ac.jp/university/lib/pdf/campuslife/kokusaikouryu/2027_ryugaku_1nen_bosyu.pdf,官方
活水女子大学（2027年度起：活水大学）,全学部,日本国内在住者・第1回,2026-09-01,2026-10-15,2026-11-21,2026-11-26,https://www.kwassui.ac.jp/university/lib/pdf/campuslife/kokusaikouryu/2027_ryugaku_1nen_bosyu.pdf,官方
活水女子大学（2027年度起：活水大学）,全学部,日本国内在住者・第2回,2027-01-06,2027-01-30,2027-02-20,2027-02-25,https://www.kwassui.ac.jp/university/lib/pdf/campuslife/kokusaikouryu/2027_ryugaku_1nen_bosyu.pdf,官方
宇都宮共和大学,シティライフ学部,日本国内在住者・一般入試Ⅰ期,2027-01-12,2027-01-29,2027-02-06,2027-02-16,https://www.kyowa-u.ac.jp/admission/pdf/international_japan.pdf,官方
宇都宮共和大学,シティライフ学部,日本国内在住者・一般入試Ⅱ期,2027-02-05,2027-02-19,2027-02-27,2027-03-09,https://www.kyowa-u.ac.jp/admission/pdf/international_japan.pdf,官方
宇都宮共和大学,シティライフ学部,海外在住者・渡日前入学（年度未注明）,未公布,未公布,未公布,未公布,https://www.kyowa-u.ac.jp/admission/pdf/international_abroad.pdf,官方
```

### 历年数据的官方入口

- [東京科学大学理工学系入试数据](https://admissions.isct.ac.jp/ja/013/undergraduate/data)。已有 2024～2026 年官方结果，查看「私費外国人留学生特別選抜」。志願者按第一志愿归系，最终合格者可能来自其他志愿。
- [名古屋市立大学历年入试实施结果](https://www.nagoya-cu.ac.jp/admissions/application-status/result/)。历史年度同时查「総合生命理学部」。
- [大阪公立大学分年度入试资料](https://www.omu.ac.jp/admissions/ug/exam_info/summary/)。目标是看護学部的私費外国人留学生特別選抜。
- [神戸大学全日程入试结果](https://www.kobe-u.ac.jp/ja/admissions/undergraduate/results/)。核对農学部留学生选拔分项。
- [信州大学サステナブル社会協創学環入试信息](https://www.shinshu-u.ac.jp/school/sc/admission/)。先核对设立和招生年度，再查实绩。
- [山口大学历年入试数据](https://www.yamaguchi-u.ac.jp/nyushi/past/chousa/index.html)。按「私費外国人留学生」项核对医学部和教育学部，注意避开归国生徒分类。
- [立命館大学外国人留学生入试结果](https://admission.ritsumei.ac.jp/admission/international/result.html)、[徳島大学入試実施状況](https://www.tokushima-u.ac.jp/admission/admission/data.html)、[長崎大学過去の入試結果](https://www.nagasaki-u.ac.jp/nyugaku/admission/result/)、[愛知県立大学入試結果](https://www.aichi-pu.ac.jp/prospective/undergraduate/result/)、[京都女子大学入試結果](https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/index.html)、[摂南大学入試結果](https://www.setsunan.ac.jp/admission/faculty/results/)。

```csv
大学,学部,学科(可空),年度,受験者数,合格者数,来源URL,来源类型(官方/JPSS/其他),备注
```

### 2023～2026 年报录数据（已核实部分）

表中有数据缺口。来源原表是横线时，合格者数保持空白；原表是 0 时保留 0。导入前应检查待补年份、学部名称与选拔类别。

```csv
大学,学部,学科(可空),年度,受験者数,合格者数,来源URL,来源类型(官方/JPSS/其他),备注
東京科学大学,環境・社会理工学院,建築学,2026,1,0,https://admissions.isct.ac.jp/ja/013/undergraduate/data,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔
東京科学大学,環境・社会理工学院,土木・環境工学,2026,2,1,https://admissions.isct.ac.jp/ja/013/undergraduate/data,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔
東京科学大学,環境・社会理工学院,融合理工学,2026,16,20,https://admissions.isct.ac.jp/ja/013/undergraduate/data,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔
東京科学大学,環境・社会理工学院,建築学,2025,6,1,https://admissions.isct.ac.jp/plugins/cms/component_download_file.php?contentsDataId=&contentsId=&fileName=%E4%BB%A4%E5%92%8C7%E5%B9%B4%E5%BA%A6%E5%AD%A6%E5%A3%AB%E8%AA%B2%E7%A8%8B%E5%85%A5%E5%AD%A6%E9%81%B8%E6%8A%9C%E5%AE%9F%E6%96%BD%E7%B5%90%E6%9E%9C&key=eca27c62e161e852034c633dc48b3074.pdf&pageId=3041&prevId=&type=1,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔
東京科学大学,環境・社会理工学院,土木・環境工学,2025,2,0,https://admissions.isct.ac.jp/plugins/cms/component_download_file.php?contentsDataId=&contentsId=&fileName=%E4%BB%A4%E5%92%8C7%E5%B9%B4%E5%BA%A6%E5%AD%A6%E5%A3%AB%E8%AA%B2%E7%A8%8B%E5%85%A5%E5%AD%A6%E9%81%B8%E6%8A%9C%E5%AE%9F%E6%96%BD%E7%B5%90%E6%9E%9C&key=eca27c62e161e852034c633dc48b3074.pdf&pageId=3041&prevId=&type=1,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔
東京科学大学,環境・社会理工学院,融合理工学,2025,20,20,https://admissions.isct.ac.jp/plugins/cms/component_download_file.php?contentsDataId=&contentsId=&fileName=%E4%BB%A4%E5%92%8C7%E5%B9%B4%E5%BA%A6%E5%AD%A6%E5%A3%AB%E8%AA%B2%E7%A8%8B%E5%85%A5%E5%AD%A6%E9%81%B8%E6%8A%9C%E5%AE%9F%E6%96%BD%E7%B5%90%E6%9E%9C&key=eca27c62e161e852034c633dc48b3074.pdf&pageId=3041&prevId=&type=1,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔
東京科学大学,環境・社会理工学院,建築学,2024,3,2,https://admissions.isct.ac.jp/plugins/cms/component_download_file.php?contentsDataId=&contentsId=&fileName=data-01&key=002a09d606e3b1ab1b931d2c1de354b4.pdf&pageId=3041&prevId=&type=1,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔；当年度为東京工業大学
東京科学大学,環境・社会理工学院,土木・環境工学,2024,0,0,https://admissions.isct.ac.jp/plugins/cms/component_download_file.php?contentsDataId=&contentsId=&fileName=data-01&key=002a09d606e3b1ab1b931d2c1de354b4.pdf&pageId=3041&prevId=&type=1,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔；当年度为東京工業大学
東京科学大学,環境・社会理工学院,融合理工学,2024,17,19,https://admissions.isct.ac.jp/plugins/cms/component_download_file.php?contentsDataId=&contentsId=&fileName=data-01&key=002a09d606e3b1ab1b931d2c1de354b4.pdf&pageId=3041&prevId=&type=1,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔；当年度为東京工業大学
東京科学大学,環境・社会理工学院,建築学,2023,4,2,https://admissions.titech.ac.jp/admissions/pdf/r5-3-record-gakushi7625389.pdf,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔；当年度为東京工業大学
東京科学大学,環境・社会理工学院,土木・環境工学,2023,3,2,https://admissions.titech.ac.jp/admissions/pdf/r5-3-record-gakushi7625389.pdf,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔；当年度为東京工業大学
東京科学大学,環境・社会理工学院,融合理工学,2023,12,16,https://admissions.titech.ac.jp/admissions/pdf/r5-3-record-gakushi7625389.pdf,官方,以第一志愿志願者数代替受験者数；合格为第2次选拔；当年度为東京工業大学
信州大学,サステナブル社会協創学環,,2023～2026,,,https://www.shinshu-u.ac.jp/school/sc/,官方,新设；2027年4月开设
山口大学,医学部,医学科,2026,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2026/04/r8jisshijokyo.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 看護学専攻,2026,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2026/04/r8jisshijokyo.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 検査技術科学専攻,2026,1,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2026/04/r8jisshijokyo.pdf,官方,私費外国人選抜
山口大学,教育学部,,2026,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2026/04/r8jisshijokyo.pdf,官方,私費外国人選抜；学部合计
山口大学,医学部,医学科,2025,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2025/04/r7jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 看護学専攻,2025,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2025/04/r7jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 検査技術科学専攻,2025,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2025/04/r7jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,教育学部,,2025,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2025/04/r7jitusijoukyou.pdf,官方,私費外国人選抜；学部合计
山口大学,医学部,医学科,2024,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2024/04/r6jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 看護学専攻,2024,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2024/04/r6jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 検査技術科学専攻,2024,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2024/04/r6jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,教育学部,,2024,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2024/04/r6jitusijoukyou.pdf,官方,私費外国人選抜；学部合计
山口大学,医学部,医学科,2023,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2023/04/R5jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 看護学専攻,2023,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2023/04/R5jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,医学部,保健学科 検査技術科学専攻,2023,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2023/04/R5jitusijoukyou.pdf,官方,私費外国人選抜
山口大学,教育学部,,2023,0,0,https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2023/04/R5jitusijoukyou.pdf,官方,私費外国人選抜；学部合计
京都女子大学,心理共生学部,心理共生学科,2026,2,2,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2026/n0oio700000034lk-att/n0oio700000034og.pdf,官方,外国人留学生入学試験
京都女子大学,発達教育学部,教育学科,2026,1,0,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2026/n0oio700000034lk-att/n0oio700000034og.pdf,官方,外国人留学生入学試験
京都女子大学,文学部,日本語日本文学科,2026,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2026/n0oio700000034lk-att/n0oio700000034og.pdf,官方,志願者数为0；受験者数和合格者数原表均为横线
京都女子大学,文学部,英語文化コミュニケーション学科,2026,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2026/n0oio700000034lk-att/n0oio700000034og.pdf,官方,志願者数为0；受験者数和合格者数原表均为横线
京都女子大学,文学部,歴史学科,2026,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2026/n0oio700000034lk-att/n0oio700000034og.pdf,官方,志願者数为0；受験者数和合格者数原表均为横线
京都女子大学,法学部,法学科,2026,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2026/n0oio700000034lk-att/n0oio700000034og.pdf,官方,志願者数为0；受験者数和合格者数原表均为横线
摂南大学,法学部,法律学科,2026,1,1,https://sakura-2.setsunan.ac.jp/admission/faculty/results/files/2026/2026_ryuugakusei.pdf,官方,外国人留学生入試
摂南大学,法学部,法律学科,2025,0,,https://sakura-2.setsunan.ac.jp/admission/faculty/results/files/2026/2026_ryuugakusei.pdf,官方,志願者数为0；受験者数和合格者数原表均为横线
摂南大学,現代社会学部,現代社会学科,2026,1,0,https://sakura-2.setsunan.ac.jp/admission/faculty/results/files/2026/2026_ryuugakusei.pdf,官方,外国人留学生入試
摂南大学,現代社会学部,現代社会学科,2025,2,1,https://sakura-2.setsunan.ac.jp/admission/faculty/results/files/2026/2026_ryuugakusei.pdf,官方,外国人留学生入試
摂南大学,看護学部,看護学科,2026,2,0,https://sakura-2.setsunan.ac.jp/admission/faculty/results/files/2026/2026_ryuugakusei.pdf,官方,外国人留学生入試
摂南大学,看護学部,看護学科,2025,1,1,https://sakura-2.setsunan.ac.jp/admission/faculty/results/files/2026/2026_ryuugakusei.pdf,官方,外国人留学生入試
```

### 待核对的院系范围

以下为调查范围，用来定位资料。部分名称可能含原始录入误差或跨年度改组，导入前以当年官网为准。已录入的院系只需补缺失年度或分项。

- 東京科学大学：環境・社会理工学院
- 名古屋市立大学：理学部
- 大阪公立大学：看護学部
- 神戸大学：農学部
- 信州大学：サステナブル社会協創学環
- 山口大学：医学部、教育学部
- 岐阜大学：教育学部
- 立命館大学：デザイン・アート学部
- 立教大学：コミュニティ福祉学部
- 佐賀大学：医学部、教育学部、芸術地域デザイン学部
- 南山大学：経営学部
- 大阪教育大学：教育協働学科
- 宮崎大学：地域資源創成学部
- 富山大学：芸術文化学部、都市デザイン学部
- 岩手大学：獣医学部
- 弘前大学：教育学部
- 徳島大学：医学部、歯学部、薬学部
- 新潟大学：医学部
- 日本女子大学：建築デザイン学部、経済学部
- 東京学芸大学：学校教育教員養成課程、教育支援課程
- 東京都市大学：デザイン・データ科学部、創発デザイン工学環
- 東京電機大学：システムデザイン学部
- 東洋大学：環境イノベ―ション学部
- 福島大学：政経学部、食農学部
- 秋田大学：医学部
- 龍谷大学：情報学部、理工学部、環境サステナビリティ学部
- 茨城大学：地域未来共創学環
- 近畿大学：产能理工学部、情報学科
- 長崎大学：医学部、情報デ一夕科学部、薬学部
- 静岡大学：グローバル共創科学部、教育学部
- 駒澤大学：グローバル・メディア・スタディーズ学部、医療健康科学部
- 鳥取大学：医学部
- 鹿児島大学：医学部
- 名城大学：人間学部、外国語学部、都市情報学部
- 大東文化大学：スポーツ・ 健康科学部
- 宮城大学：看護学群、食産業学群
- 愛媛大学：医学部、教育学部
- 愛知大学：社会情報学部
- 愛知県立大学：教育福祉学部、看護学部
- 昭和女子大学：環境デザイン学部
- 東京農業大学：地城環境科学部
- 西南学院大学：外国語学部、神学部
- 長崎県立大学：国际社会学部、地域创造学部、情报システム学部、看护营养学部、经营学部
- 長野大学：共創情報科学部、地域経営学部
- 静岡県立大学：食品栄養科学部
- 香川大学：医学部
- 京都女子大学：心理共生学部、文学部、法学部、発達教育学部、食科学部
- 仙台白百合大学：人间学部
- 共立女子大学：建築・デザイン学部
- 北海道医療大学：医疗技术学部
- 北海道情報大学：情報メディア学部、総合情報学部
- 十文字学園女子大学：文学部
- 和洋女子大学：AIライフデザイン学部、家政学部
- 四国大学：デジタル创生学部、生活科学部、看护学部
- 四天王寺大学：教育学部、文学部、社会学部
- 大妻女子大学：データサイエンス学部、比較文化学部
- 大正大学：仏教学部、地域創生学部、情報科学部、表現学部
- 大阪工業大学：知的財産学部
- 大阪産業大学：建築・環境デザイン学部
- 大阪経済法科大学：経営学部
- 大阪電気通信大学：建築・デザイン学部
- 宮城学院女子大学：学艺学部、生活科学部
- 岡山理科大学：教育学部、理学部
- 帝京科学大学：医療科学部
- 愛知工業大学：情報科学部、経営学部
- 摂南大学：法学部、現代社会学部、看護学部
- 明星大学：データサイエンス学環
- 東北工業大学：建築学部
- 桜美林大学：グローバル‧コミュニケーション学群、教育探究科学群
- 沖縄大学：人文学部、经发商学部
- 活水女子大学：健康生活学部、国际文化学部
- 甲南女子大学：国際学部、文学部
- 白百合女子大学：文学部
- 目白大学：韓国学部
- 神戸女学院大学：心理学部、生命環境学部
- 神戸学院大学：法学部
- 福岡大学：スポーツ科学部、薬学部
- 福岡工業大学：デジタルメディア学部
- 追手門学院大学：地域創造学部、心理学部、文学部、法学部、社会学部、経済学部
- 関東学院大学：建築・環境学部
- 静岡理工科大学：建築・ 都市デザイン学部
- 鹿児島国際大学：国際文化学部、福祉社会学部、経済学部
- 麗沢大学：工学部
- 中部大学：応用生物学部、教育学部、理工学部
- 京都橘大学：デジタルメディア学部、国際学部
- 城西国際大学：原清单只备注海外出愿需先联系学校；待明确目标学部
- 大阪女学院大学：国際教養学部
- 敬愛大学：情報マネジメント学部
- 日本福祉大学：スポ一ツ科学部、健康科学部、教育·心理学部、総合政策学部
- 明海大学：ホスピタリティ·ツーリズム学部
- 長崎総合科学大学：先端工学部
- 開智国際大学：教育学部

### 回写

Claude 可从 `main` 读取最新交接内容。在 `claude/ok-j0k5er` 分支更新同名 `HANDOFF.md` 时，注明复核结果、实际导入的记录数量、尚待补查的院系和证据链接。若尚未导入，写明当前状态。

## Codex 补充交接（2026-11-28）

本批 48 条记录均附官方原表链接。请按「大学＋学部＋学科＋年度」查重。10 条的合格栏原表为空白或横线，CSV 保留为空。系统若必须填写数字，请先跳过并回写这些记录。备注标有「以志願者数代替」的行必须保留该口径。

- 立命館大学デザイン・アート学部 2026 年新设，2023～2025 年未开设。 [学校开设资料](https://www.ritsumei.ac.jp/da/pdf/da-2026overview.pdf)
- 岩手大学共同獣医学科 2023～2024 年属于農学部，2025 年起属于獣医学部。本批按现学部归集，备注保留当年归属。
- 核对首批导入中的山口大学 2026 年「医学部／保健学科 検査技術科学専攻」。官方原表为受験 1 人、合格 0 人，Claude 首批回写概述写为全部 0。请核对库内该条实际录入值，如有误修正原条目。 [山口大学官方原表](https://www.yamaguchi-u.ac.jp/nyushi/wp-content/uploads/2026/04/r8jisshijokyo.pdf)
- 原 92 校范围仍有缺项。爱知县立大学 2023～2024、岐阜大学 2023、京都女子大学 2023～2024、德岛大学 2023～2025 等年份待继续查证，下面的数值只覆盖列出的年度和学科。

```csv
大学,学部,学科(可空),年度,受験者数,合格者数,来源URL,来源类型(官方/JPSS/其他),备注
立命館大学,デザイン・アート学部,デザイン・アート学科,2026,65,10,https://admission.ritsumei.ac.jp/assets/file/2026/admisson/international/result.pdf,官方,外国人留学生入学試験（後期）；以志願者数代替受験者数；合格为最终合格
岩手大学,獣医学部,共同獣医学科,2026,2,0,https://www.iwate-u.ac.jp/upload/R8-1.syousai.pdf,官方,私費外国人留学生選抜
岩手大学,獣医学部,共同獣医学科,2025,1,0,https://www.iwate-u.ac.jp/upload/R7syousai.pdf,官方,私費外国人留学生選抜
岩手大学,獣医学部,共同獣医学科,2024,2,0,https://www.iwate-u.ac.jp/upload/R6syousaipdf.pdf,官方,私費外国人留学生選抜；当年属農学部；按同一学科沿革归入现獣医学部
岩手大学,獣医学部,共同獣医学科,2023,1,0,https://www.iwate-u.ac.jp/upload/R5syousai.pdf,官方,私費外国人留学生選抜；当年属農学部；按同一学科沿革归入现獣医学部
長崎大学,医学部,医学科,2026,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R08-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,医学部,保健学科,2026,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R08-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬学科,2026,1,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R08-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬科学科,2026,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R08-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,情報データ科学部,情報データ科学科,2026,10,6,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R08-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜；按校方合计汇总 A（一般枠）／B（推薦枠）／C（国際バカロレア枠）
長崎大学,医学部,医学科,2025,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R07-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,医学部,保健学科,2025,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R07-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬学科,2025,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R07-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬科学科,2025,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R07-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,情報データ科学部,情報データ科学科,2025,7,4,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R07-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜；按校方合计汇总 A（一般枠）／B（推薦枠）／C（国際バカロレア枠）
長崎大学,医学部,医学科,2024,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R06-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,医学部,保健学科,2024,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R06-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬学科,2024,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R06-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬科学科,2024,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R06-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,情報データ科学部,情報データ科学科,2024,18,10,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R06-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜；按校方合计汇总 A（一般枠）／B（推薦枠）／C（国際バカロレア枠）
長崎大学,医学部,医学科,2023,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R05-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,医学部,保健学科,2023,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R05-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬学科,2023,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R05-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,薬学部,薬科学科,2023,0,0,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R05-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜
長崎大学,情報データ科学部,情報データ科学科,2023,10,10,https://www.nagasaki-u.ac.jp/nyugaku/admission/result/file/R05-Kikoku-Syakai-Gaikoku-Jisshi.pdf,官方,外国人留学生選抜；按校方合计汇总 A（一般枠）／B（推薦枠）／C（国際バカロレア枠）
愛知県立大学,教育福祉学部,教育発達学科,2026,0,0,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r8/result08.html,官方,外国人留学生特別選抜；保留当年网页首行名称；网页另列保育幼児教育コース
愛知県立大学,教育福祉学部,保育幼児教育コース,2026,0,0,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r8/result08.html,官方,外国人留学生特別選抜
愛知県立大学,教育福祉学部,社会福祉学科,2026,1,1,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r8/result08.html,官方,外国人留学生特別選抜
愛知県立大学,看護学部,看護学科,2026,0,0,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r8/result08.html,官方,外国人留学生特別選抜
愛知県立大学,教育福祉学部,小学校教育コース,2025,0,0,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r7/result07.html,官方,外国人留学生特別選抜
愛知県立大学,教育福祉学部,保育幼児教育コース,2025,0,0,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r7/result07.html,官方,外国人留学生特別選抜
愛知県立大学,教育福祉学部,社会福祉学科,2025,0,0,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r7/result07.html,官方,外国人留学生特別選抜
愛知県立大学,看護学部,看護学科,2025,0,0,https://www.aichi-pu.ac.jp/prospective/undergraduate/result/r7/result07.html,官方,外国人留学生特別選抜
京都女子大学,文学部,国文学科,2025,1,0,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2025/boogco000000gown-att/boogco000000nkcv.pdf,官方,外国人留学生入学試験；保留当年学科名称
京都女子大学,文学部,英語文化コミュニケーション学科,2025,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2025/boogco000000gown-att/boogco000000nkcv.pdf,官方,外国人留学生入学試験；志願者数为0；受験者数和合格者数原表均为横线
京都女子大学,文学部,史学科,2025,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2025/boogco000000gown-att/boogco000000nkcv.pdf,官方,外国人留学生入学試験；志願者数为0；受験者数和合格者数原表均为横线
京都女子大学,発達教育学部,教育学科,2025,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2025/boogco000000gown-att/boogco000000nkcv.pdf,官方,外国人留学生入学試験；志願者数为0；受験者数和合格者数原表均为横线
京都女子大学,心理共生学部,心理共生学科,2025,3,1,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2025/boogco000000gown-att/boogco000000nkcv.pdf,官方,外国人留学生入学試験；保留当年学科名称
京都女子大学,法学部,法学科,2025,0,,https://www.kyoto-wu.ac.jp/nyushi/daigaku/kekka/2025/boogco000000gown-att/boogco000000nkcv.pdf,官方,外国人留学生入学試験；志願者数为0；受験者数和合格者数原表均为横线
岐阜大学,教育学部,,2026,1,1,https://www.gifu-u.ac.jp/upload/R8_nyushitoukeisiryou.pdf,官方,私費外国人留学生選抜；学部合计
岐阜大学,教育学部,,2025,0,,https://www.gifu-u.ac.jp/upload/R7_nyushitoukeisiryou.pdf,官方,私費外国人留学生選抜；2人志愿、0人受験；合格栏原表留空
岐阜大学,教育学部,,2024,1,1,https://www.gifu-u.ac.jp/upload/R6_nyusitoukeisiryou.pdf,官方,私費外国人留学生選抜；学部合计
徳島大学,医学部,医学科,2026,3,0,https://www.tokushima-u.ac.jp/fs/5/0/3/7/3/9/_/R8shihi_2.pdf,官方,私費外国人留学生選抜；以志願者数代替受験者数
徳島大学,医学部,保健学科 看護学,2026,0,,https://www.tokushima-u.ac.jp/fs/5/0/3/7/3/9/_/R8shihi_2.pdf,官方,私費外国人留学生選抜；以志願者数代替受験者数；合格栏原表留空
徳島大学,医学部,保健学科 放射線技術科学,2026,0,,https://www.tokushima-u.ac.jp/fs/5/0/3/7/3/9/_/R8shihi_2.pdf,官方,私費外国人留学生選抜；以志願者数代替受験者数；合格栏原表留空
徳島大学,医学部,保健学科 検査技術科学,2026,0,,https://www.tokushima-u.ac.jp/fs/5/0/3/7/3/9/_/R8shihi_2.pdf,官方,私費外国人留学生選抜；以志願者数代替受験者数；合格栏原表留空
徳島大学,歯学部,歯学科,2026,0,,https://www.tokushima-u.ac.jp/fs/5/0/3/7/3/9/_/R8shihi_2.pdf,官方,私費外国人留学生選抜；以志願者数代替受験者数；合格栏原表留空
徳島大学,薬学部,薬学科,2026,0,,https://www.tokushima-u.ac.jp/fs/5/0/3/7/3/9/_/R8shihi_2.pdf,官方,私費外国人留学生選抜；以志願者数代替受験者数；合格栏原表留空
```

## 2027 年度募集要项复核｜第 1 批（P0，2026-11-29）

覆盖学校 **日本大学**。逐条复核 134 条学部外国人留学生选拔记录（ID 1206–1339）。43 条大学入学共通测试记录属于另一选拔方式。页码取要项印刷页码。校方把艺术学部设计学科和运动科学部列为两阶段选考，初次选考日期或结果附在备注，现有日程栏保留最终阶段日期。

法学部和国际关系学部第 1、2 期均同时要求 EJU 和 JLPT N2 以上。文理学部第 1 期 EJU 为出愿要件，第 2 期用于选考。艺术学部以 JLPT 或 EJU 满足出愿资格，不把 EJU 用作校内考试科目。

### 日本大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
1206,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1206,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1207,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1207,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1208,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1208,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1209,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1209,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1210,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1210,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1211,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1211,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1212,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1212,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1213,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1213,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1214,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1214,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1215,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1215,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1216,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1216,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1217,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1217,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1217,考试内容,社会学小论文及基础知识笔试、日语、英语、口头试问（可按考生人数安排集体形式）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,37,
1218,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1218,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1219,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1219,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1219,考试内容,教育基础知识笔试、日语、口头试问（考生较多时为集体形式）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,37,
1220,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1220,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1221,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1221,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1222,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1222,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1223,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1223,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1224,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1224,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上；「数学（コース2）」120点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1225,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1225,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上；「数学（コース2）」120点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1226,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1226,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1227,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1227,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1228,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1228,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,第1期；2025年11月或2026年6月；EJU作为出愿资格
1229,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,40,EJU、论文和面试各有最低标准
1230,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,40,EJU、论文和面试各有最低标准
1231,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,40,EJU、论文和面试各有最低标准
1232,考试内容,按EJU成绩选考，无校内考试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,40,
1233,考试内容,按EJU成绩选考，无校内考试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,40,
1234,考试内容,按EJU成绩选考，无校内考试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,40,
1235,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,43,各选考环节设最低标准；EJU与英语外部考试成绩按校方换算
1235,考试内容,书类审查、EJU和英语外部考试成绩、口头试问,https://www.nihon-u.ac.jp/assets/202608240101.pdf,43,须提交有效TOEIC L&R正式成绩或TOEFL iBT正式成绩
1236,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,43,各选考环节设最低标准；EJU与英语外部考试成绩按校方换算
1236,考试内容,书类审查、EJU和英语外部考试成绩、口头试问,https://www.nihon-u.ac.jp/assets/202608240101.pdf,43,须提交有效TOEIC L&R正式成绩或TOEFL iBT正式成绩
1237,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,43,各选考环节设最低标准；EJU与英语外部考试成绩按校方换算
1237,考试内容,书类审查、EJU和英语外部考试成绩、口头试问,https://www.nihon-u.ac.jp/assets/202608240101.pdf,43,须提交有效TOEIC L&R正式成绩或TOEFL iBT正式成绩
1238,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1239,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1240,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1241,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1242,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1243,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1244,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1245,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1245,考试内容,作曲、任选一首器乐曲演奏、面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,47,
1246,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1246,考试内容,任选一首器乐曲演奏、日语小论文（80分钟、约1000字）、面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,47,
1247,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1247,考试内容,实技（小组讨论、含问答的事前课题发表）、面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,47,事前向音乐学科提交约600字日文
1248,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1249,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1250,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1251,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1252,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1253,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1254,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1255,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1256,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1256,考试内容,日语作文（60分钟、600字）、实技（热身及按现场命题用台词、舞蹈等作约2分钟自由表现）、面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,47,
1257,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1258,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1259,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46,可代替EJU出愿资格。选择EJU时须同时满足日语240分及记述35分
1259,考试内容,第一轮铅笔素描（4小时），第二轮面试（须携带5件自作作品）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,46–47,初试2026-12-06／初试发表2026-12-08；既有考试日及合格发表栏对应复试及最终结果
1260,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,
1260,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,与EJU同时要求
1261,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,
1261,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,与EJU同时要求
1262,考试内容,初审为EJU成绩、运动经历表及志望理由书；复试为小论文、口头试问及面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,58,初审结果2026-10-20；既有日期为复试及最终结果
1263,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1264,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1265,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1266,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1267,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1268,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1269,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1270,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1271,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1272,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1273,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1274,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1275,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1276,考试内容,面接（一部学科含口頭試問）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,59,
1277,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1277,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1277,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1278,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1278,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1278,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1279,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1279,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1279,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1280,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1280,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1280,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1281,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1281,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1281,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1282,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1282,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1282,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1283,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1283,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1283,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1284,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1284,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1284,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1285,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1285,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1285,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1286,考试内容,日语面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,65,
1287,考试内容,日语面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,65,
1288,考试内容,日语面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,65,
1289,考试内容,日语面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,65,
1290,考试内容,日语面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,65,
1291,考试内容,日语面试,https://www.nihon-u.ac.jp/assets/202608240101.pdf,65,
1292,JLPT要求,N1程度の日本語力（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,67,日语授课所需水平
1293,学校期别,第1期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,68,
1293,考试内容,日语理解力测试（约30分钟模拟授课及约20分钟选择题）、日语小论文（500～600字，60分钟）、日语个人面试（约10分钟）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,68,
1293,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,68,仅建议
1294,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1295,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1296,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1297,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1298,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1299,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1300,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1301,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1302,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1303,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1304,OK,,https://www.nihon-u.ac.jp/assets/202608240101.pdf,70,
1305,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1305,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1306,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1306,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1307,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1307,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1308,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1308,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1309,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,
1309,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,32,与EJU同时要求
1310,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1311,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1312,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1313,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1313,EJU科目,日本語（記述含む）＋総合科目（出題言語：日本語または英語）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,37,
1314,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1314,EJU分数要求,「日本語」（読解，聴解・聴読解）の合計得点が300点以上；「日本語」（記述）の合計得点が40点以上,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36,综合科目使用英语出题（p.37），属于科目语言条件
1314,EJU科目,日本語（記述含む）＋総合科目（出題言語：英語）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,37,
1315,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1316,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1316,考试内容,口头试问（可按考生人数安排集体形式）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,37,
1317,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1318,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1318,考试内容,口头试问（考生较多时为集体形式）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,37,
1319,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1320,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1321,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1322,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1322,EJU科目,日本語（記述含む）＋理科1科目自由選択または数学コース1,https://www.nihon-u.ac.jp/assets/202608240101.pdf,37,理科及数学出题语言为日语
1323,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1324,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1325,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1326,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1327,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,36–37,
1328,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,
1328,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,与EJU同时要求
1329,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,
1329,JLPT要求,N2以上合格,https://www.nihon-u.ac.jp/assets/202608240101.pdf,55,与EJU同时要求
1330,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1330,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1330,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1331,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1331,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1331,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1332,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1332,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1332,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1333,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1333,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1333,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1334,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1334,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1334,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1335,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1335,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1335,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1336,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1336,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1336,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1337,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1337,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1337,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1338,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,
1338,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,仅建议，EJU仍必需
1338,EJU分数要求,数値非公表,https://www.nihon-u.ac.jp/assets/202608240101.pdf,62,各选考环节设最低标准
1339,学校期别,第2期,https://www.nihon-u.ac.jp/assets/202608240101.pdf,68,学校第2期；按2026-11-20截止归系统一期
1339,考试内容,日语理解力测试（约30分钟模拟授课及约20分钟选择题）、日语小论文（500～600字，60分钟）、日语个人面试（约10分钟）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,68,
1339,JLPT要求,N2レベル以上が望ましい（合格証明は必須でない）,https://www.nihon-u.ac.jp/assets/202608240101.pdf,68,仅建议
```

## 2027 年度募集要项复核｜第 2 批（P1，2026-11-29）

覆盖学校 **東洋大学**。复核现有 80 条学部记录，另列 1 条遗漏的本校考场记录及 9 条官方 4 月入学在线选拔记录。页码取要项印刷页码。12 月实施场依校方日程记录，出愿截止为 10 月 27 日，按系统规则归一期。12 月 EJU 利用场允许以 2026 年 11 月回准考证出愿，校方随后照会成绩。考试日与合格发表栏采用最终阶段日期，早阶段安排见备注。

### 東洋大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
2527,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2528,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2529,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2530,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2531,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2532,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2533,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2533,考试内容,英语笔试＋面试,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,7,
2534,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2535,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2536,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2537,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2538,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2539,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2540,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2541,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2542,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2543,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2544,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2544,考试内容,书类审查、面试（含事前适性测试范围的口试）、外部英语成绩,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,7,
2545,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2546,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2546,考试内容,英语笔试、面试、实技（按题平面构成及说明文）,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,7,
2547,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2548,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2549,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2550,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2551,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2552,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2553,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2554,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2555,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2556,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2557,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2558,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2558,EJU科目,日本語（記述含む）＋理科（化学・生物）,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,10,生命科学科无数学。生物資源学科要求数学コース2
2558,考试内容,英语笔试、面试（含生物及化学口试）,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,7,
2559,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2559,考试内容,英语笔试、书类审查、面试,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,7,
2560,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2561,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2562,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2563,学校期别,10月・11月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2563,考试内容,初试为英语笔试；达到基准者参加复试面试,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,8,EJU日语成绩纳入评分；初试2026-10-18，达标发表2026-10-26；既有日期对应复试及最终结果
2564,学校期别,10月・11月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2564,考试内容,初试为英语笔试；达到基准者参加复试书类审查及面试,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,8,EJU日语成绩纳入评分；初试2026-10-18，达标发表2026-10-26；既有日期对应复试及最终结果
2565,学校期别,10月・11月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2565,考试内容,初试为英语笔试；达到基准者参加复试书类审查及面试,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,8,EJU日语成绩纳入评分；初试2026-10-18，达标发表2026-10-26；既有日期对应复试及最终结果
2566,学校期别,10月・11月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2566,考试内容,初试为英语笔试；达到基准者参加复试书类审查及面试,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,8,EJU日语成绩纳入评分；初试2026-10-18，达标发表2026-10-26；既有日期对应复试及最终结果
2567,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2567,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2568,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2568,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2569,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2569,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2570,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2570,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2571,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2571,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2572,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2572,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2572,考试内容,英语笔试、书类审查、面试,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,9,
2573,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2573,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2574,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2574,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2574,考试内容,英语笔试、面试（可能采用集体形式）,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,9,
2575,状态,不再招生,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,9,仅指12月实施场，2027要项的该场只列会計ファイナンス学科，マーケティング学科依然在10月・11月场招生（p.8）
2576,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2576,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2577,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2577,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2578,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2578,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2579,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2579,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2579,考试内容,面试、书类审查,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,9,
2580,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2580,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2581,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2581,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2582,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2582,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2583,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2583,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2584,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2584,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2584,考试内容,书类审查、面试（含事前适性测试范围的口试）、外部英语成绩,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,9,
2585,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2585,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2586,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2586,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2586,考试内容,面试、实技（按题平面构成及说明文）,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,9,
2587,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2587,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2588,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2588,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2589,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2589,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2590,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2590,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2591,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2591,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2592,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2592,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2593,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2593,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2594,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2594,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2595,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2595,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2596,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2596,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2597,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2597,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2598,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2598,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2598,EJU科目,日本語（記述含む）＋理科（化学・生物）,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,10,生命科学科无数学。生物資源学科要求数学コース2
2598,考试内容,英语笔试、面试（含生物及化学口试）,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,9,
2599,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2599,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2600,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2600,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2601,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2601,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2602,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2602,EJU分数要求,なし,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5・16,2026年11月回可先交准考证复印件；校方向JASSO照会。EJU必需。日本語得点300点（記述を含む）以上に相当する日本語能力仅建议，数值不是出愿门槛
2603,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2604,学校期别,10月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,
2605,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
2606,学校期别,12月実施,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,6,2026-10-27截止；按系统日期规则属一期
,新增,大学=東洋大学;学部=経営学部;学科=会計ファイナンス学科;学校期别=12月実施;出愿开始=2026-10-23;出愿截止=2026-10-27;考试日=2026-12-13;合格发表=2027-01-08;考试内容=英语笔试、书类审查、面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/japan/international_entry-exam_2027.pdf,5–6・9–10・16,EJU是必需，300分（含记述）仅建议；2026年11月回可先交准考证复印件
,新增,大学=東洋大学;学部=国際学部;学科=国際地域学科 国際地域専攻;考试方式=海外直考;学校期别=オンライン利用タイプA;出愿开始=2026-09-30;出愿截止=2026-10-02;考试日=2026-12-12;合格发表=2027-01-08;考试内容=书类审查（含外部成绩及规定课题）、英语在线面试;EJU科目=不要;JLPT=不可,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,6–7,英语授课；适用的英语及标准化考试成绩条件按类型A要项
,新增,大学=東洋大学;学部=国際学部;学科=グローバル・イノベーション学科;考试方式=海外直考;学校期别=オンライン利用タイプA;出愿开始=2026-09-30;出愿截止=2026-10-02;合格发表=2026-12-15;考试内容=书类审查（含外部成绩）;EJU科目=不要;JLPT=不可,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,6–7,英语授课；适用的英语及标准化考试成绩条件按类型A要项
,新增,大学=東洋大学;学部=国際学部;学科=国際地域学科 国際地域専攻;考试方式=海外直考;学校期别=オンライン利用タイプB;出愿开始=2026-11-09;出愿截止=2026-11-11;考试日=2026-12-13;合格发表=2027-01-08;考试内容=书类审查、外部英语成绩、在线面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回・26年11月回;EJU分数要求=日本語300点以上（記述を含む）;JLPT=可;JLPT要求=N2以上合格,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,12–14・18,EJU或JLPT择一；本方式原则上针对海外居住者
,新增,大学=東洋大学;学部=国際観光学部;学科=国際観光学科;考试方式=海外直考;学校期别=オンライン利用タイプB;出愿开始=2026-11-09;出愿截止=2026-11-11;考试日=2026-12-13;合格发表=2027-01-08;考试内容=书类审查、日语在线面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回・26年11月回;EJU分数要求=日本語300点以上（記述を含む）;JLPT=可;JLPT要求=N2以上合格,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,12–14・18,EJU或JLPT择一；本方式原则上针对海外居住者
,新增,大学=東洋大学;学部=情報連携学部;学科=情報連携学科;考试方式=海外直考;学校期别=オンライン利用タイプB;出愿开始=2026-11-09;出愿截止=2026-11-11;考试日=2026-12-13;合格发表=2027-01-08;考试内容=书类审查、事前适性测试和外部英语成绩、在线面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回;EJU分数要求=日本語280点以上（記述を含む）;JLPT=不可,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,12–14・18,信息连携学科限定EJU，不接受2026年11月回；在日本居住者满足要项规定也可报考
,新增,大学=東洋大学;学部=福祉社会デザイン学部;学科=社会福祉学科;考试方式=海外直考;学校期别=オンライン利用タイプB;出愿开始=2026-11-09;出愿截止=2026-11-11;考试日=2026-12-13;合格发表=2027-01-08;考试内容=书类审查、在线面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回・26年11月回;EJU分数要求=日本語300点以上（記述を含む）;JLPT=可;JLPT要求=N2以上合格,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,12–14・18,EJU或JLPT择一；本方式原则上针对海外居住者
,新增,大学=東洋大学;学部=環境イノベーション学部;学科=環境イノベーション学科;考试方式=海外直考;学校期别=オンライン利用タイプB;出愿开始=2026-11-09;出愿截止=2026-11-11;考试日=2026-12-13;合格发表=2027-01-08;考试内容=书类审查、外部英语成绩、含数学和理科口试的在线面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回・26年11月回;EJU分数要求=日本語300点以上（記述を含む）;JLPT=可;JLPT要求=N2以上合格,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,12–14・18,EJU或JLPT择一；本方式原则上针对海外居住者
,新增,大学=東洋大学;学部=食環境科学部;学科=食環境科学科;考试方式=海外直考;学校期别=オンライン利用タイプB;出愿开始=2026-11-09;出愿截止=2026-11-11;考试日=2026-12-13;合格发表=2027-01-08;考试内容=书类审查、外部英语成绩、在线面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回・26年11月回;EJU分数要求=日本語300点以上（記述を含む）;JLPT=可;JLPT要求=N2以上合格,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,12–14・18,EJU或JLPT择一；本方式原则上针对海外居住者
,新增,大学=東洋大学;学部=食環境科学部;学科=フードデータサイエンス学科;考试方式=海外直考;学校期别=オンライン利用タイプB;出愿开始=2026-11-09;出愿截止=2026-11-11;考试日=2026-12-13;合格发表=2027-01-08;考试内容=书类审查、外部英语成绩、在线面试;EJU科目=日本語（記述含む）;EJU指定回=25年6月回・25年11月回・26年6月回・26年11月回;EJU分数要求=日本語300点以上（記述を含む）;JLPT=可;JLPT要求=N2以上合格,https://www.toyo.ac.jp/nyushi/content/dam/toyowebstyle/admission/admission-data/international-student/requirements-online/apr/online-entry-exam_2027_apr_ja.pdf,12–14・18,EJU或JLPT择一；本方式原则上针对海外居住者
```

## 2027 年度募集要项复核｜第 3 批（P1，2026-11-29）

覆盖学校 **流通科学大学**。复核现有 77 条，另补渡日前 EJU 利用型公开选拔的 14 条。境内校内考试、境内 EJU 利用型、渡日前面试型及渡日前 EJU 利用型按各自要项核对。校内考试和境内 EJU 利用型的学校第Ⅱ期均于 2026-11-30 截止，系统归一期；学校第Ⅲ、Ⅳ期按实际截止日归二期。页码取要项印刷页码。

### 流通科学大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
374,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
374,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
374,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
374,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
374,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
375,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
375,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
375,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
375,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
375,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
376,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
376,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
376,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
376,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
376,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
377,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
377,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
377,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
377,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
377,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
378,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
378,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
378,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
378,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
378,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
379,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
379,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
379,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
379,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
379,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
380,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
380,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
380,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
380,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
380,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
381,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
381,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
381,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
381,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
381,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
382,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
382,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
382,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
382,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
382,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
383,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
383,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
383,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
383,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
383,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
384,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
384,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
384,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
384,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
384,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
385,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
385,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
385,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
385,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
385,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
386,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
386,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
386,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
386,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
386,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
387,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
387,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
387,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
387,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
387,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
388,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
388,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
388,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
388,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
388,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
389,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
389,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
389,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
389,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
389,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
390,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
390,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
390,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
390,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
390,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
391,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
391,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
391,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
391,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
391,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
392,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
392,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
392,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
392,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
392,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
393,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
393,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
393,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
393,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
393,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
394,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3,按校方期别；系统判定以各期实际截止日为准
394,EJU指定回,无固定回次（出愿截止前可提交正式成绩）,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4・6,使用EJU证明日语能力时适用；校方中国版要项未列回次
394,EJU分数要求,200点以上（日本語・読解／聴解／聴読解の合計）または記述ありで240点以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,仅为日语能力替代证明之一；JLPT或校方列出的其他日语考试也可
394,JLPT要求,N2以上,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,4,另接受指定的BJT、JPT、J.TEST、TOPJ或NAT-TEST等同等证明
394,考试内容,书类审查、由大学指定会场连线进行日语面试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_china_bosyu.pdf,3・5,中国版要项；越南版列相同日程和日语能力条件
2330,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2330,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2331,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2331,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2332,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2332,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2333,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2333,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2334,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2334,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2335,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2335,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2336,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2336,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2337,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2337,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2338,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2338,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2339,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2339,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2340,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2340,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2341,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2341,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2342,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2342,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2343,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2343,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2344,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2344,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2345,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2345,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2346,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2346,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2347,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2347,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2348,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2348,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2349,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2349,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2350,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2350,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2351,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2351,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2352,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2352,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2353,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2353,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2354,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2354,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2355,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2355,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2356,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2356,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2357,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1,按校方期别；系统判定以各期实际截止日为准
2357,JLPT要求,N2以上または同等程度の日本語能力資格,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,1–2,校内考试的外部日语成绩评价及出愿资格见要项
2358,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2358,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2358,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2358,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,6,2025年4月起实施的场次；出愿时必须提交可验证成绩
2359,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2359,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2359,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2359,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,6,2025年4月起实施的场次；出愿时必须提交可验证成绩
2360,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2360,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2360,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2360,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,6,2025年4月起实施的场次；出愿时必须提交可验证成绩
2361,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2361,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2361,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2361,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,6,2025年4月起实施的场次；出愿时必须提交可验证成绩
2362,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2362,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2362,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2362,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,6,2025年4月起实施的场次；出愿时必须提交可验证成绩
2363,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2363,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2363,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2363,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,6,2025年4月起实施的场次；出愿时必须提交可验证成绩
2364,学校期别,Ⅰ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2364,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2364,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2364,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,6,2025年4月起实施的场次；出愿时必须提交可验证成绩
2365,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2365,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2365,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2366,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2366,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2366,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2367,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2367,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2367,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2368,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2368,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2368,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2369,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2369,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2369,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2370,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2370,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2370,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2371,学校期别,Ⅱ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2371,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2371,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2372,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2372,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2372,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2373,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2373,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2373,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2374,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2374,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2374,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2375,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2375,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2375,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2376,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2376,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2376,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2377,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2377,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2377,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2378,学校期别,Ⅲ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2378,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2378,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2379,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2379,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2379,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2380,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2380,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2380,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2381,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2381,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2381,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2382,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2382,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2382,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2383,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2383,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2383,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2384,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2384,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2384,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
2385,学校期别,Ⅳ期,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5,按校方期别；系统判定以各期实际截止日为准
2385,JLPT要求,,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,EJU必需；此方式未列JLPT为出愿要求或替代
2385,考试内容,按EJU成绩及出愿书类选考，无校内考试,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/foreigner_bosyu.pdf,5–6,
,新增,大学=流通科学大学;学部=商学部;学科=マーケティング学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅰ期;出愿开始=2026-09-09;出愿截止=2026-09-28;合格发表=2026-11-02;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=商学部;学科=経営学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅰ期;出愿开始=2026-09-09;出愿截止=2026-09-28;合格发表=2026-11-02;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=経済学部;学科=経済学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅰ期;出愿开始=2026-09-09;出愿截止=2026-09-28;合格发表=2026-11-02;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=経済学部;学科=経済情報学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅰ期;出愿开始=2026-09-09;出愿截止=2026-09-28;合格发表=2026-11-02;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=人間社会学部;学科=心理社会学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅰ期;出愿开始=2026-09-09;出愿截止=2026-09-28;合格发表=2026-11-02;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=人間社会学部;学科=観光学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅰ期;出愿开始=2026-09-09;出愿截止=2026-09-28;合格发表=2026-11-02;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=人間社会学部;学科=人間健康学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅰ期;出愿开始=2026-09-09;出愿截止=2026-09-28;合格发表=2026-11-02;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=商学部;学科=マーケティング学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅱ期;出愿开始=2026-11-09;出愿截止=2026-11-30;合格发表=2026-12-25;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=商学部;学科=経営学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅱ期;出愿开始=2026-11-09;出愿截止=2026-11-30;合格发表=2026-12-25;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=経済学部;学科=経済学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅱ期;出愿开始=2026-11-09;出愿截止=2026-11-30;合格发表=2026-12-25;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=経済学部;学科=経済情報学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅱ期;出愿开始=2026-11-09;出愿截止=2026-11-30;合格发表=2026-12-25;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=人間社会学部;学科=心理社会学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅱ期;出愿开始=2026-11-09;出愿截止=2026-11-30;合格发表=2026-12-25;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=人間社会学部;学科=観光学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅱ期;出愿开始=2026-11-09;出愿截止=2026-11-30;合格发表=2026-12-25;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
,新增,大学=流通科学大学;学部=人間社会学部;学科=人間健康学科;考试方式=海外直考;学校期别=渡日前EJU利用型 Ⅱ期;出愿开始=2026-11-09;出愿截止=2026-11-30;合格发表=2026-12-25;考试内容=EJU成绩及出愿书类审查;EJU科目=日本語＋理科・総合科目・数学から1科目以上;EJU指定回=2025年4月以降実施分（出願時に証明提出）;JLPT=非必要;JLPT要求=N2以上または指定された他の日本語能力証明,https://www.umds.ac.jp/wp-content/themes/umds/assets/imgs/admission/admission-info/2027/examination-overseas_bosyu.pdf,2–5,EJU必需。另须满足官方指定的一项日语能力证明；以EJU作证明则日语不含记述200分以上或含记述240分以上；JLPT不能替代作为选考科目的EJU
```

## 2027 年度募集要项复核｜第 4 批（P1，2026-11-29）

覆盖学校 **第一工科大学**。复核现有 70 条（留学生一般 A、B 方式，各 7 期），另列指定校推荐的 10 条。校方要项有 1～7 期。第 4 期于 2026-12-10 截止，按系统规则仍归一期。第 1 期结果公布年份为 2026 年。页码取要项印刷页码。

### 第一工科大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
2198,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2198,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2199,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2199,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2200,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2200,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2201,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2201,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2202,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2202,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2203,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2204,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2205,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2206,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2207,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2208,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2209,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2210,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2211,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2212,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2213,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2214,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2215,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2216,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2217,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2218,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2219,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2220,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2221,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2222,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2223,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2224,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2225,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2226,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2227,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2228,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2229,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2230,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2231,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2232,考试内容,校内日语笔试、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,A方式无需提交EJU或JLPT成绩
2233,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2233,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2233,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2233,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2234,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2234,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2234,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2234,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2235,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2235,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2235,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2235,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2236,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2236,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2236,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2236,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2237,合格发表,2026-10-08,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,留学生一般第1期
2237,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2237,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2237,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2238,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2238,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2238,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2239,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2239,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2239,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2240,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2240,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2240,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2241,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2241,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2241,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2242,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2242,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2242,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2243,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2243,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2243,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2244,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2244,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2244,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2245,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2245,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2245,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2246,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2246,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2246,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2247,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2247,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2247,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2248,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2248,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2248,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2249,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2249,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2249,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2250,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2250,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2250,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2251,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2251,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2251,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2252,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2252,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2252,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2253,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2253,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2253,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2254,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2254,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2254,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2255,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2255,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2255,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2256,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2256,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2256,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2257,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2257,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2257,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2258,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2258,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2258,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2259,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2259,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2259,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2260,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2260,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2260,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2261,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2261,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2261,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2262,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2262,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2262,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2263,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2263,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2263,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2264,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2264,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2264,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2265,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2265,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2265,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2266,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2266,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2266,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
2267,EJU指定回,要項上は指定なし（出願時に成績通知書の写しを提出）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・9,B方式；可选JLPT、EJU或BJT
2267,JLPT要求,N2レベル以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,满足任一项即可：JLPT、EJU日语（不含记述）200分以上、BJT 400分以上
2267,考试内容,外部日语成绩、面试、书类审查（出席率及成绩）,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,9,
,新增,大学=第一工科大学;学部=航空工学部;学科=航空工学科;学校期别=留学生指定校推薦 1期;出愿开始=2026-10-06;出愿截止=2026-10-15;考试日=2026-10-24;合格发表=2026-11-06;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=情報・ＡＩ・データサイエンス学科;学校期别=留学生指定校推薦 1期;出愿开始=2026-10-06;出愿截止=2026-10-15;考试日=2026-10-24;合格发表=2026-11-06;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=機械システム工学科;学校期别=留学生指定校推薦 1期;出愿开始=2026-10-06;出愿截止=2026-10-15;考试日=2026-10-24;合格发表=2026-11-06;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=環境エンジニアリング学科;学校期别=留学生指定校推薦 1期;出愿开始=2026-10-06;出愿截止=2026-10-15;考试日=2026-10-24;合格发表=2026-11-06;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=建築デザイン学科;学校期别=留学生指定校推薦 1期;出愿开始=2026-10-06;出愿截止=2026-10-15;考试日=2026-10-24;合格发表=2026-11-06;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=航空工学部;学科=航空工学科;学校期别=留学生指定校推薦 2期;出愿开始=2026-11-02;出愿截止=2026-11-12;考试日=2026-11-21;合格发表=2026-12-03;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=情報・ＡＩ・データサイエンス学科;学校期别=留学生指定校推薦 2期;出愿开始=2026-11-02;出愿截止=2026-11-12;考试日=2026-11-21;合格发表=2026-12-03;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=機械システム工学科;学校期别=留学生指定校推薦 2期;出愿开始=2026-11-02;出愿截止=2026-11-12;考试日=2026-11-21;合格发表=2026-12-03;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=環境エンジニアリング学科;学校期别=留学生指定校推薦 2期;出愿开始=2026-11-02;出愿截止=2026-11-12;考试日=2026-11-21;合格发表=2026-12-03;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
,新增,大学=第一工科大学;学部=工学部;学科=建築デザイン学科;学校期别=留学生指定校推薦 2期;出愿开始=2026-11-02;出愿截止=2026-11-12;考试日=2026-11-21;合格发表=2026-12-03;考试内容=面试、书类审查及自我陈述;EJU科目=日本語（記述を除く）;EJU指定回=要項上は指定なし;EJU分数要求=200点以上（記述を除く）;JLPT=可;JLPT要求=N2以上,https://kagoshima.daiichi-koudai.ac.jp/wp-content/uploads/2026/06/2027_nyushiyoko_ryugakusei.pdf,3・11,指定校推荐；日语能力可用JLPT、EJU或BJT 400分以上，须获指定校推荐且专愿
```

## 2027 年度募集要项复核｜第 5 批（P1，2026-11-29）

覆盖学校 **九州産業大学**。复核现有 64 条，另列艺术学部普通／渡日前选拔的 40 条及校方推荐选拔的 26 条。境内选拔仅前期使用 EJU 日语记述。渡日前在线选拔前后期均使用记述，并要求在境外参加 EJU。两种方式前期均认可 2026 年 11 月回，出愿时提交准考证复印件。JLPT N2 在推荐选拔仅可替代出愿分数资格，仍须参加 EJU。页码取要项印刷页码。

### 九州産業大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
494,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
494,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
495,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
495,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
496,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
496,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
497,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
497,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
498,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
498,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
499,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
499,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
500,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
500,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
501,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
501,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
502,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
502,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
503,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
503,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
504,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
504,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
505,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
505,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
506,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
506,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
507,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
507,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
508,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
508,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
509,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
509,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
510,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
510,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
511,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
511,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
512,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
512,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
513,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
513,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
514,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
514,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
515,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
515,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
516,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
516,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
517,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
517,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
518,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
518,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
519,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
519,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
520,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
520,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
521,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
521,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
522,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
522,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
523,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
523,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
524,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
524,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
525,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,6,
525,考试内容,在线面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,5,渡日前方式，指定EJU须在日本国外受验
5357,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5357,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5358,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5358,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5359,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5359,考试内容,面试（含日语朗读，含读解及记述能力提问）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5360,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5360,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5361,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5361,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5362,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5362,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5363,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5363,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5364,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5364,考试内容,面试（含日语朗读，含日语听写）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5365,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5365,考试内容,面试（含日语朗读，含日语听写）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5366,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5366,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5367,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5367,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5368,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5368,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5369,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5369,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5370,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5370,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5371,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5371,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5372,学校期别,前期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,前期出愿时可用2026年11月EJU，按要项提交准考证复印件（境外版p.12／境内版p.13）
5372,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,5,
5373,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5373,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5374,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5374,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5375,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5375,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5376,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5376,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5377,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5377,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5378,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5378,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5379,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5379,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5380,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5380,考试内容,面试（含日语朗读，含日语听写）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5381,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5381,考试内容,面试（含日语朗读，含日语听写）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5382,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5382,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5383,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5383,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5384,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5384,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5385,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5385,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5386,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5386,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5387,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5387,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
5388,学校期别,後期日程,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,7,
5388,考试内容,面试（含日语朗读）、书类审查,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,6,
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 美術専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 メディア芸術専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 写真専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 映像メディア専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 グラフィックデザイン専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 イラストレーションデザイン専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 生産造形デザイン専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 空間演出デザイン専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 情報デザイン専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 企画デザイン専攻;考试方式=留学生考试;学校期别=前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=日语朗读及面试、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 美術専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 メディア芸術専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 写真専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 映像メディア専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 グラフィックデザイン専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 イラストレーションデザイン専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 生産造形デザイン専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 空間演出デザイン専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 情報デザイン専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 企画デザイン専攻;考试方式=留学生考试;学校期别=後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=日语朗读及面试（自作作品或作品集）、书类审查、在小论文和铅笔素描中任选一项;EJU科目=日本語（記述を除く）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/15-1.pdf,4–7・13,
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 美術専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 メディア芸術専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 写真専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 映像メディア専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 グラフィックデザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 イラストレーションデザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 生産造形デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 空間演出デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 情報デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 企画デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 前期日程;出愿开始=2026-12-01;出愿截止=2026-12-07;考试日=2027-01-23;合格发表=2027-02-12;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 美術専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 メディア芸術専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 写真専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 映像メディア専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 グラフィックデザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 イラストレーションデザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 生産造形デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 空間演出デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 情報デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 企画デザイン専攻;考试方式=海外直考;学校期别=渡日前オンライン方式 後期日程;出愿开始=2027-02-13;出愿截止=2027-02-18;考试日=2027-03-08;合格发表=2027-03-17;考试内容=在线面试含日语朗读及作品展示、书类审查;EJU科目=日本語（記述含む）;EJU指定回=26年6月回・26年11月回;EJU分数要求=なし;JLPT=不可,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/16-1.pdf,4–6・12,指定EJU须在日本国外受验
,新增,大学=九州産業大学;学部=国際文化学部;学科=国際文化学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=国際文化学部;学科=日本文化学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=人間科学部;学科=臨床心理学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=人間科学部;学科=子ども教育学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=人間科学部;学科=スポーツ健康科学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=経済学部;学科=経済学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=商学部;学科=経営・流通学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=地域共創学部;学科=観光学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、日语听写;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=地域共創学部;学科=地域づくり学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、日语听写;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=理工学部;学科=情報科学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、数学口试;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=理工学部;学科=機械電気創造工学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、数学口试;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=理工学部;学科=スマートコミュニケーション工学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、数学口试;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=生命科学部;学科=生命科学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、数学口试;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=建築都市工学部;学科=建築学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、数学口试;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=建築都市工学部;学科=住居・インテリア学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、数学口试;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=建築都市工学部;学科=都市デザイン工学科;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、数学口试;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 美術専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=芸術表現学科 メディア芸術専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 写真専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=写真・映像メディア学科 映像メディア専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 グラフィックデザイン専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=ビジュアルデザイン学科 イラストレーションデザイン専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 生産造形デザイン専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=生活環境デザイン学科 空間演出デザイン専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 情報デザイン専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
,新增,大学=九州産業大学;学部=芸術学部;学科=ソーシャルデザイン学科 企画デザイン専攻;学校期别=外国人留学生推薦選抜（日本語能力重視型）;出愿开始=2026-11-02;出愿截止=2026-11-09;考试日=2026-11-22;合格发表=2026-12-01;考试内容=书类审查、面试及日语朗读、携带一件自作作品并发表;EJU科目=日本語;EJU指定回=26年6月回・26年11月回;EJU分数要求=2026年度日本留学試験（第1回）「日本語」の合計が220点以上（出願資格）;JLPT=可;JLPT要求=N2以上（可代替出愿分数资格；仍须受验EJU）,https://www.kyusan-u.ac.jp/nyushi/internet-ap/pdf/2026/14-1.pdf,4–5,需要所属校长等推荐；用N2出愿仍须参加2026年度第1回或第2回EJU日语。数值门槛仅可用第1回成绩
```

## 2027 年度募集要项复核｜第 6 批（P1，2026-11-29）

覆盖学校 **大阪産業大学**。复核现有 54 条。学校公布四种方式。一般前、后期都要参加校内日语笔试，JLPT 或 EJU 可作为折算成绩。EJU 利用型不用到校参加考试，信息设计及系统工学另外要求 JLPT N2 以上。JLPT 利用型要求 N1，并安排面试。页码取校方在入试网站公开的电子要项印刷页码。

### 大阪産業大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
2144,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2144,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2144,考试内容,校内日语笔试、根据报名陈述面试、体能及游泳实技,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2145,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2145,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2145,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2146,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2146,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2146,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2147,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2147,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2147,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2148,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2148,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2148,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2149,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2149,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2149,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2150,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2150,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2150,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2151,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2151,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2151,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2152,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2152,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2152,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2153,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2153,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2153,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2154,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2154,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2154,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2155,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2155,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2155,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2156,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2156,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2156,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2157,学校期别,一般前期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2157,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2157,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2158,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2158,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2159,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2159,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2160,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2160,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2161,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2161,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2162,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2162,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2163,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2163,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2163,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2164,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2164,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2164,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2165,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2165,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2165,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2166,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2166,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2166,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2167,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2167,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2167,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2168,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2168,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2168,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2169,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2169,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2169,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2170,学校期别,日本留学試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2170,考试内容,按指定EJU科目成绩选考，无校内考试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,
2170,JLPT要求,N2以上合格,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,8,情報デザイン学部及システム工学部必须另有JLPT；EJU数学必须为コース2
2171,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2171,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2171,考试内容,校内日语笔试、根据报名陈述面试、体能及游泳实技,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2172,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2172,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2172,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2173,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2173,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2173,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2174,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2174,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2174,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2175,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2175,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2175,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2176,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2176,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2176,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2177,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2177,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2177,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2178,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2178,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2178,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2179,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2179,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2179,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2180,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2180,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2180,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2181,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2181,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2181,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2182,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2182,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2182,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2183,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2183,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2183,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2184,学校期别,一般後期入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6,
2184,JLPT要求,N1・N2の成績利用は任意,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,7,N1折算80分，N2折算60分；EJU日语不含记述250／300／350分也可折算60／70／80分。仍必须参加校内日语笔试，取较高成绩
2184,考试内容,校内日语笔试、根据报名陈述面试,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,6–7,
2185,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2185,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2186,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2186,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2187,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2187,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2188,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2188,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2189,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2189,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2190,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2190,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2191,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2191,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2192,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2192,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2193,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2193,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2194,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2194,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2195,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2195,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2196,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2196,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
2197,学校期别,日本語能力試験利用入学試験,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,
2197,考试内容,根据报名陈述面试，并计入JLPT N1合否结果通知书上的总分,https://pamphlet2reader.adplat.jp/document/pamphlet?id=7535800-2-63,9,N1合格为出愿条件
```

## 2027 年度募集要项复核｜第 7 批（P1，2026-11-29）

覆盖学校 **明治大学**。复核现有 42 条学部外国人留学生选拔记录。另有 9 条大学入学共通测试记录，属于另一选拔方式。Ⅰ型是两阶段选拔，Ⅱ型只审查材料。国際日本学部Ⅱ型属校方前期，商学部Ⅱ型属校方后期，后者也接受 2026 年 11 月 EJU。既有出愿日期、复试日期及最终合格发表日期与要项一致。页码取要项印刷页码。

### 明治大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
535,学校期别,前期（Ⅱ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
535,考试内容,仅书类审查，综合EJU和外部英语成绩，无校内考试,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・5,TOEFL iBT旧制48分或新制3分以上、TOEIC L&R 600分以上或IELTS 4.0以上
536,学校期别,後期（Ⅱ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・15,商学部Ⅱ型接受2026年度第2回EJU，出愿可提交准考证或成绩确认书复印件；截止日2026-10-27，按系统规则为一期
536,考试内容,仅书类审查，综合EJU和外部英语成绩，无校内考试,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・5,TOEFL iBT旧制48分或新制3分以上，或TOEIC L&R 600分以上
999,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
999,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-23；须提交TOEFL iBT，2026-01-20及以前考试45分以上，之后3分以上
1000,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1000,考试内容,初审书类审查；复试口頭試問（オンライン）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-12；TOEFL iBT旧制48分或新制3分以上，或TOEIC L&R 600分以上
1001,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1001,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-06；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1002,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1002,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-06；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1003,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1003,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-06；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1004,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1004,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1005,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1005,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1006,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1006,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1007,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1007,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1008,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1008,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1009,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1009,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1010,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1010,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1011,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1011,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1012,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1012,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1013,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1013,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1014,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1014,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1015,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1015,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1016,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1016,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1017,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1017,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-21
1018,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1018,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1019,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1019,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1020,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1020,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1021,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1021,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1022,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1022,考试内容,初审书类审查；复试小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1023,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1023,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1024,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1024,考试内容,初审书类审查；复试数学＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1025,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1025,考试内容,初审书类审查；复试数学＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1026,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1026,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-20；须提交TOEFL iBT或TOEIC L&R，校方未设该英语考试出愿最低分
1027,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1027,考试内容,初审书类审查；复试小論文＋面接,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-12；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1028,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1028,考试内容,初审书类审查；复试小論文＋面接,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-12；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1029,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1029,考试内容,初审书类审查；复试小論文＋面接,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-12；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1030,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1030,考试内容,初审书类审查；复试小論文＋面接,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-12；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1031,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1031,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-18；须提交TOEFL iBT旧制41分或新制3分以上
1032,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1032,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-18；须提交TOEFL iBT旧制41分或新制3分以上
1033,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1033,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-18；须提交TOEFL iBT旧制41分或新制3分以上
1034,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1034,考试内容,初审书类审查；复试小論文＋面接,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-10；TOEFL iBT旧制42分或新制3分以上，或TOEIC L&R 550分以上
1035,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1035,考试内容,初审书类审查；复试口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-11-24；TOEFL iBT旧制44分或新制3分以上、TOEIC L&R 565分以上或IELTS 4.0以上
1036,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1036,考试内容,初审书类审查；复试数学·小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-26；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1037,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1037,考试内容,初审书类审查；复试数学·小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-26；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
1038,学校期别,前期（Ⅰ型）,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3,
1038,考试内容,初审书类审查；复试数学·小論文＋口頭試問,https://www.meiji.ac.jp/cip/prospective/admission_exams/6t5h7p00000ivf38-att/yoko.pdf,3・19,初审结果2026-10-26；须提交TOEFL iBT、TOEIC L&R或IELTS之一，校方未设该英语考试出愿最低分
```

## 2027 年度募集要项复核｜第 8 批（P1，2026-11-29）

覆盖学校 **麗澤大学**（清单写作「麗沢大学」）。复核现有 48 条，国内与国外分别查对应要项。经济及经营学部使用 EJU 日语 277 分（不含记述）或 JLPT N1；国内适用的是校内日语免试条件。工学部两期、国内外均须提交有效 JLPT N1 成绩，并审查英语资格。国内外的Ⅰ期和Ⅱ期日程分别一致。页码取要项印刷页码。

### 麗澤大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
128,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
128,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
128,考试内容,外部日语与英语成绩、书类审查、在线面试（使用日语与英语）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
129,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
129,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
129,考试内容,外部日语与英语成绩、书类审查、在线面试（使用日语与英语）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
130,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
130,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
130,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
131,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
131,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
131,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
132,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
132,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,8–10,可替代EJU日语成绩
132,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,8–10,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
133,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
133,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
133,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
133,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
134,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
134,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
134,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
134,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
135,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
135,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
135,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
135,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
136,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
136,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
136,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
136,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
137,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
137,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
137,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
137,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
138,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
138,EJU科目,不要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,工学部使用JLPT N1
138,EJU指定回,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
138,EJU分数要求,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
138,JLPT,必要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
138,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
138,考试内容,在线日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
139,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
139,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
139,考试内容,在线日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
140,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
140,EJU科目,日本語,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可用有效EJU、JLPT及该学部认可的日语证明
140,EJU指定回,"25年6月回,25年11月回,26年6月回,26年11月回",https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,5,
140,JLPT,可,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,
140,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
140,考试内容,外部日语与英语成绩、书类审查、在线面试（使用日语与英语）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
141,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
141,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
141,考试内容,外部日语与英语成绩、书类审查、在线面试（使用日语与英语）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
142,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
142,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
142,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
143,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
143,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,可替代EJU日语成绩
143,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,4–6,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
144,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
144,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,8–10,可替代EJU日语成绩
144,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,8–10,认可EJU日语、JLPT或J.TEST A–C；英语用TOEIC、TOEFL或IELTS
145,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
145,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
145,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
145,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
146,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
146,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
146,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
146,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
147,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
147,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
147,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
147,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
148,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
148,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
148,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
148,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
149,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
149,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,使用EJU满足日语要求时适用
149,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,可替代EJU日语成绩
149,考试内容,外部日语与英语成绩、书类审查、在线面试,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,12–14,日语可用符合条件的EJU或JLPT成绩
150,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
150,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
150,考试内容,在线日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
151,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,3,
151,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
151,考试内容,在线日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_overseas%20use.pdf,16・18,
3859,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3859,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3859,考试内容,面试（使用日语与英语），未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3860,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3860,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3860,考试内容,面试（使用日语与英语），未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3861,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3861,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3861,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3862,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3862,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3862,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3863,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3863,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,8–9,达到等级可免校内日语考试
3863,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,8–9,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3864,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3864,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3864,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3864,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3865,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3865,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3865,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3865,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3866,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3866,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3866,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3866,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3867,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3867,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3867,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3867,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3868,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3868,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3868,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3868,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3869,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3869,EJU科目,不要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,工学部使用JLPT N1
3869,EJU指定回,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3869,EJU分数要求,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3869,JLPT,必要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3869,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3869,考试内容,日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3870,学校期别,Ⅰ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3870,EJU科目,不要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,工学部使用JLPT N1
3870,EJU指定回,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3870,EJU分数要求,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3870,JLPT,必要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3870,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3870,考试内容,日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3871,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3871,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3871,考试内容,面试（使用日语与英语），未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3872,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3872,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3872,考试内容,面试（使用日语与英语），未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3873,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3873,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3873,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3874,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3874,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,达到等级可免校内日语考试
3874,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,4–5,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3875,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3875,JLPT要求,N2以上合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,8–9,达到等级可免校内日语考试
3875,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,8–9,日语免试条件为EJU日语250分（不含记述）、JLPT N2以上或J.TEST A–C 600分以上
3876,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3876,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3876,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3876,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3877,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3877,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3877,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3877,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3878,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3878,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3878,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3878,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3879,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3879,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3879,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3879,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3880,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3880,EJU分数要求,「日本語」（記述を除く）277点以上,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,用于免校内日语考试
3880,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,达到等级可免校内日语考试
3880,考试内容,面试，未满足免试条件时加考校内日语或英语,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,12–13,日语免试条件为EJU日语277分（不含记述）或JLPT N1
3881,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3881,EJU科目,不要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,工学部使用JLPT N1
3881,EJU指定回,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3881,EJU分数要求,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3881,JLPT,必要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3881,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3881,考试内容,日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3882,学校期别,Ⅱ期,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,3,
3882,EJU科目,不要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,工学部使用JLPT N1
3882,EJU指定回,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3882,EJU分数要求,,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3882,JLPT,必要,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3882,JLPT要求,N1合格；JLPT 2025年度第2回（12月）または2026年度第1回（7月）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
3882,考试内容,日英双语面试、JLPT成绩、书类审查（含外部英语成绩）,https://www.reitaku-u.ac.jp/admissions/pdf/1_Admission%20Hand_Book_for%20International%20Student_domestic%20use.pdf,16・18,
```

## 2027 年度募集要项复核｜第 9 批（P1，2026-11-29）

覆盖学校 **日本経済大学**。现有 48 条对应东京涩谷校区的一般入试 A、B 类型。两类型各期的日程一致。B 类型接受指定外部日语考试之一，官方要项没有规定 JLPT N2 或固定 EJU 回次。另列福冈及神户三宫校区同类一般入试 84 条。东京一般入试第 6 期于 2027-03-02 截止，福冈、神户三宫于 2027-03-04 截止。页码取要项印刷页码。

### 日本経済大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
3345,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3346,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3347,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3348,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3349,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3350,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3351,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3352,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3353,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3354,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3355,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3356,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3357,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3358,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3359,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3360,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3361,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3362,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3363,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3364,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3365,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3366,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3367,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3368,考试内容,书类审查、校内日语笔试、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3369,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3369,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3369,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3370,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3370,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3370,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3371,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3371,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3371,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3372,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3372,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3372,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3373,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3373,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3373,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3374,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3374,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3374,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3375,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3375,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3375,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3376,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3376,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3376,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3377,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3377,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3377,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3378,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3378,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3378,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3379,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3379,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3379,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3380,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3380,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3380,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3381,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3381,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3381,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3382,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3382,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3382,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3383,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3383,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3383,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3384,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3384,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3384,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3385,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3385,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3385,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3386,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3386,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3386,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3387,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3387,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3387,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3388,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3388,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3388,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3389,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3389,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3389,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3390,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,部分面试使用英语；须满足要项所列英语资格或适用地区条件
3390,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3390,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3391,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3391,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3391,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
3392,考试内容,外部日语考试成绩、书类审查、面试、校内日语能力测试,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13,
3392,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,公开要项未指定固定回次。EJU、JLPT、JPT、BJT或J.TEST择一
3392,JLPT要求,指定日语考试成绩择一；JLPT等级未规定,https://shibuya.jue.ac.jp/uploads/2026/11/271105nyuushiyoko_oversea_web.pdf,13–14,可用JLPT成绩替代EJU日语
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプA;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプB;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプA;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプB;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプA;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプB;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプA;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプB;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプA;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプB;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプA;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=経済学科 試験タイプB;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプA;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプB;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプA;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプB;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプA;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプB;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプA;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプB;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプA;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプB;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプA;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=健康スポーツ経営学科 試験タイプB;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプA;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプB;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプA;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプB;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプA;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプB;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプA;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプB;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプA;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプB;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプA;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=経営学科 試験タイプB;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプA;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプB;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプA;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプB;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプA;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプB;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプA;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプB;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプA;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプB;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプA;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=グローバルビジネス学科 試験タイプB;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩；面试使用部分英语，须满足英语资格或适用地区条件
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプA;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプB;学校期别=福岡キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプA;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプB;学校期别=福岡キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプA;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプB;学校期别=福岡キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプA;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプB;学校期别=福岡キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプA;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプB;学校期别=福岡キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプA;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=书类审查、日语笔试、面试、校内日语能力测试;EJU科目=不要;JLPT=非必要,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経営学部;学科=芸創プロデュース学科 試験タイプB;学校期别=福岡キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=外部日语成绩、书类审查、面试、校内日语能力测试;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://storage.googleapis.com/studio-design-asset-files/projects/bXqzDnj3WD/s-1x1_daebf69e-1610-4c25-ad20-c6f94817a6ca.pdf,14・17,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=神戸三宮キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=日语笔试、含口试的面试、书类审查;EJU科目=不要;JLPT=非必要,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=神戸三宮キャンパス 1期;出愿开始=2026-09-01;出愿截止=2026-09-30;考试日=2026-10-10;合格发表=2026-10-19;考试内容=外部日语成绩、含口试的面试、书类审查;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=神戸三宮キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=日语笔试、含口试的面试、书类审查;EJU科目=不要;JLPT=非必要,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=神戸三宮キャンパス 2期;出愿开始=2026-10-05;出愿截止=2026-11-04;考试日=2026-11-14;合格发表=2026-11-24;考试内容=外部日语成绩、含口试的面试、书类审查;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=神戸三宮キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=日语笔试、含口试的面试、书类审查;EJU科目=不要;JLPT=非必要,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=神戸三宮キャンパス 3期;出愿开始=2026-11-09;出愿截止=2026-12-02;考试日=2026-12-12;合格发表=2026-12-21;考试内容=外部日语成绩、含口试的面试、书类审查;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=神戸三宮キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=日语笔试、含口试的面试、书类审查;EJU科目=不要;JLPT=非必要,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=神戸三宮キャンパス 4期;出愿开始=2026-12-14;出愿截止=2027-01-20;考试日=2027-01-30;合格发表=2027-02-08;考试内容=外部日语成绩、含口试的面试、书类审查;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=神戸三宮キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=日语笔试、含口试的面试、书类审查;EJU科目=不要;JLPT=非必要,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=神戸三宮キャンパス 5期;出愿开始=2027-01-25;出愿截止=2027-02-10;考试日=2027-02-20;合格发表=2027-03-01;考试内容=外部日语成绩、含口试的面试、书类审查;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプA;学校期别=神戸三宮キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=日语笔试、含口试的面试、书类审查;EJU科目=不要;JLPT=非必要,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,该方式适用于未考过指定外部日语考试者
,新增,大学=日本経済大学;学部=経済学部;学科=商学科 試験タイプB;学校期别=神戸三宮キャンパス 6期;出愿开始=2027-02-15;出愿截止=2027-03-04;考试日=2027-03-12;合格发表=2027-03-19;考试内容=外部日语成绩、含口试的面试、书类审查;EJU科目=日本語（可用认可的外部日语考试替代）;EJU指定回=要項上は指定なし;EJU分数要求=なし;JLPT=可;JLPT要求=等級指定なし,https://kobe.jue.ac.jp/wp-content/uploads/sites/4/2026/07/2027%E5%B9%B4%E5%BA%A6%E5%85%A5%E5%AD%A6%E8%A9%A6%E9%A8%93%E8%A6%81%E9%A0%85%E3%80%80%E7%95%99%E5%AD%A6%E7%94%9Fpdf.pdf,13・16,须交EJU、JLPT、JPT、BJT或J.TEST其中一项的成绩
```

## 2027 年度募集要项复核｜第 10 批（P1，2026-11-29）

覆盖学校 **武蔵野大学**。复核现有 37 条，以校方标注 10 月 23 日更新的要项为准。グローバル学部开设Ⅰ～Ⅲ期，其他列出的学部开设Ⅰ、Ⅲ期。グローバルビジネス学科要求英语资格，EJU／JLPT 成绩为已受验者附交。グローバルコミュニケーション学科以 JLPT 替代 EJU 时须提交 N1 受验成绩。既有报名、复试及最终合格发表日期与要项一致。页码取要项印刷页码。

### 武蔵野大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
2670,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2670,EJU科目,日本語（記述除く）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,须提交EJU或JLPT之一
2670,JLPT要求,N1を受験した成績（合格を条件としない）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,如用JLPT代替EJU，成绩限2025年起；两种考试各可提交一回
2670,考试内容,初审书类审查；复试为日语面试及口试（含英语问答），约20分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2671,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2671,EJU科目,日本語（記述除く）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,须提交EJU或JLPT之一
2671,JLPT要求,レベルを問わず受験した成績,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,如用JLPT代替EJU，成绩限2025年起；两种考试各可提交一回
2671,考试内容,初审书类审查；复试为日语面试及口试，约20分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2672,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2672,EJU科目,不要,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,EJU或JLPT已参加者须提交成绩；未参加仍可凭英语资格出愿
2672,EJU指定回,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,EJU属附交成绩
2672,EJU分数要求,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2672,JLPT,非必要,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,已参加者附交成绩
2672,JLPT要求,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,
2672,考试内容,初审书类审查；复试为英语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,英语资格为TOEFL iBT 61、IELTS Academic 5.5、TOEIC L&R 700以上之一；符合要项可免。
2673,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2673,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2674,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2674,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2675,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2675,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2676,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2676,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2677,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2677,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2678,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2678,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2679,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2679,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2680,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2680,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2681,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2681,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2682,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2682,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2683,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2683,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2684,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2684,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2685,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2685,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2686,学校期别,Ⅰ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2686,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2687,学校期别,Ⅱ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,学校Ⅱ期的出愿截止为2026-10-20，按系统规则属一期
2687,EJU科目,日本語（記述除く）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,须提交EJU或JLPT之一
2687,JLPT要求,N1を受験した成績（合格を条件としない）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,如用JLPT代替EJU，成绩限2025年起；两种考试各可提交一回
2687,考试内容,初审书类审查；复试为日语面试及口试（含英语问答），约20分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2688,学校期别,Ⅱ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,学校Ⅱ期的出愿截止为2026-10-20，按系统规则属一期
2688,EJU科目,日本語（記述除く）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,须提交EJU或JLPT之一
2688,JLPT要求,レベルを問わず受験した成績,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,如用JLPT代替EJU，成绩限2025年起；两种考试各可提交一回
2688,考试内容,初审书类审查；复试为日语面试及口试，约20分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2689,学校期别,Ⅱ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,学校Ⅱ期的出愿截止为2026-10-20，按系统规则属一期
2689,EJU科目,不要,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,EJU或JLPT已参加者须提交成绩；未参加仍可凭英语资格出愿
2689,EJU指定回,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,EJU属附交成绩
2689,EJU分数要求,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2689,JLPT,非必要,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,已参加者附交成绩
2689,JLPT要求,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,
2689,考试内容,初审书类审查；复试为英语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,英语资格为TOEFL iBT 61、IELTS Academic 5.5、TOEIC L&R 700以上之一；符合要项可免。
2690,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2690,EJU科目,日本語（記述除く）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,须提交EJU或JLPT之一
2690,JLPT要求,N1を受験した成績（合格を条件としない）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,如用JLPT代替EJU，成绩限2025年起；两种考试各可提交一回
2690,考试内容,初审书类审查；复试为日语面试及口试（含英语问答），约20分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2691,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2691,EJU科目,日本語（記述除く）,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,须提交EJU或JLPT之一
2691,JLPT要求,レベルを問わず受験した成績,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,如用JLPT代替EJU，成绩限2025年起；两种考试各可提交一回
2691,考试内容,初审书类审查；复试为日语面试及口试，约20分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2692,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2692,EJU科目,不要,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2・4,EJU或JLPT已参加者须提交成绩；未参加仍可凭英语资格出愿
2692,EJU指定回,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,EJU属附交成绩
2692,EJU分数要求,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2692,JLPT,非必要,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,已参加者附交成绩
2692,JLPT要求,,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,4,
2692,考试内容,初审书类审查；复试为英语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,英语资格为TOEFL iBT 61、IELTS Academic 5.5、TOEIC L&R 700以上之一；符合要项可免。
2693,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2693,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2694,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2694,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2695,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2695,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2696,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2696,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2697,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2697,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2698,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2698,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2699,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2699,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2700,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2700,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2701,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2701,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2702,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2702,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2703,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2703,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2704,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2704,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2705,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2705,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
2706,学校期别,Ⅲ期,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,1,
2706,考试内容,初审书类审查；复试为日语面试及口试，约15分钟,https://www.musashino-u.ac.jp/news/pdf/2027%E5%A4%96%E5%9B%BD%E4%BA%BA%E7%95%99%E5%AD%A6%E7%94%9F%E8%A6%81%E9%A0%85.pdf,2,
```

## 2027 年度募集要项复核｜第 11 批（P1，2026-11-29）

覆盖学校 **大妻女子大学、駒沢女子大学**，分别复核现有 36 条和 30 条。大妻女子大学区分外部日语成绩作加分、书类审查和小论文免试三种用途，均无统一的 EJU 出愿要求。家政学部被服学科Ⅱ期的考试及合格发表已按Ⅱ期更正。駒沢女子大学的学校期别为Ⅰ-a至Ⅲ-b，既有六期日程一致，已受验的 EJU／JLPT 成绩可作参考。页码取要项印刷页码。

### 大妻女子大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
3239,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3239,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,校方该专业不使用EJU
3239,EJU指定回,,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3239,EJU分数要求,,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3239,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3239,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3239,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,
3240,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3240,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3240,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3240,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3240,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3241,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3241,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3241,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3241,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3241,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3242,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3242,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3242,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3242,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3242,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3243,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3243,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3243,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3243,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3243,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3244,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3244,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3244,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3244,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3244,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3245,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3245,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。达该回平均值的EJU日语成绩为加分资料
3245,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,达该回平均值的EJU日语成绩为加分资料
3245,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3245,JLPT要求,N1（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3245,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,达该回平均值的EJU日语成绩为加分资料
3246,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3246,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。日语达到该回平均值，可免小论文的日语题；仍须答英语题
3246,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,日语达到该回平均值，可免小论文的日语题；仍须答英语题
3246,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3246,JLPT要求,N1（小論文の日本語設問免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3246,考试内容,书类审查、日语及英语小论文、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,日语达到该回平均值，可免小论文的日语题；仍须答英语题
3247,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3247,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3247,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3247,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3247,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3248,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3248,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3248,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3248,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3248,JLPT要求,N1（小論文免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3248,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3249,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3249,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3249,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3249,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3249,JLPT要求,N1で小論文免除、N2は加点資料,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3249,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3250,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3250,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3250,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3250,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3250,JLPT要求,N1（小論文免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3250,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3251,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3251,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值时可提交作为参考
3251,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值时可提交作为参考
3251,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3251,JLPT要求,N1（任意の書類審査資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3251,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值时可提交作为参考
3252,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3252,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值时可提交作为参考
3252,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值时可提交作为参考
3252,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3252,JLPT要求,N1（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3252,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值时可提交作为参考
3253,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3253,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,
3254,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3254,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,
3255,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3255,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3255,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3255,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3255,JLPT要求,N1（小論文免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3255,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3256,学校期别,Ⅰ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3256,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3256,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3256,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3256,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3257,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3257,考试日,2027-02-13,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3257,合格发表,2027-02-17,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,13,
3257,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,校方该专业不使用EJU
3257,EJU指定回,,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3257,EJU分数要求,,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3257,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3257,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3257,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,
3258,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3258,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3258,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3258,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3258,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3259,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3259,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3259,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3259,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3259,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3260,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3260,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3260,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3260,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3260,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3261,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3261,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3261,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3261,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3261,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3262,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3262,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3262,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3262,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3262,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3263,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3263,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。达该回平均值的EJU日语成绩为加分资料
3263,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,达该回平均值的EJU日语成绩为加分资料
3263,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3263,JLPT要求,N1（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3263,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,达该回平均值的EJU日语成绩为加分资料
3264,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3264,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。日语达到该回平均值，可免小论文的日语题；仍须答英语题
3264,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,日语达到该回平均值，可免小论文的日语题；仍须答英语题
3264,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3264,JLPT要求,N1（小論文の日本語設問免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3264,考试内容,书类审查、日语及英语小论文、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,日语达到该回平均值，可免小论文的日语题；仍须答英语题
3265,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3265,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3265,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3265,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3265,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
3266,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3266,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3266,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3266,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3266,JLPT要求,N1（小論文免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3266,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3267,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3267,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3267,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3267,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3267,JLPT要求,N1で小論文免除、N2は加点資料,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3267,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3268,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3268,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3268,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3268,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3268,JLPT要求,N1（小論文免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3268,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3269,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3269,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值时可提交作为参考
3269,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值时可提交作为参考
3269,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3269,JLPT要求,N1（任意の書類審査資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3269,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值时可提交作为参考
3270,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3270,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值时可提交作为参考
3270,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值时可提交作为参考
3270,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3270,JLPT要求,N1（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3270,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值时可提交作为参考
3271,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3271,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,
3272,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3272,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,
3273,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3273,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。EJU日语达到该回平均值或JLPT N1可免小论文
3273,EJU分数要求,平均点以上,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语达到该回平均值或JLPT N1可免小论文
3273,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3273,JLPT要求,N1（小論文免除の選択肢）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3273,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,EJU日语达到该回平均值或JLPT N1可免小论文
3274,学校期别,Ⅱ期,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,10,
3274,EJU科目,不要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,EJU日语可提交。成绩为可选评分资料
3274,JLPT,非必要,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3274,JLPT要求,N1またはN2（任意の加点資料）,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,8,
3274,考试内容,书类审查、日语小论文（60分钟）、面试及口试,https://www.otsuma.ac.jp/wp-content/uploads/2026/06/nyushi2027_international-student_and_working-adult_guideline.pdf,9,成绩为可选评分资料
```

### 駒沢女子大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
4712,学校期别,Ⅰ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4712,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4712,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4713,学校期别,Ⅰ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4713,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4713,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4714,学校期别,Ⅰ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4714,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4714,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4715,学校期别,Ⅰ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4715,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4715,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4716,学校期别,Ⅰ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4716,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4716,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4717,学校期别,Ⅰ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4717,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4717,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4718,学校期别,Ⅰ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4718,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4718,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4719,学校期别,Ⅰ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4719,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4719,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4720,学校期别,Ⅰ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4720,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4720,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4721,学校期别,Ⅰ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4721,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4721,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4722,学校期别,Ⅱ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4722,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4722,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4723,学校期别,Ⅱ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4723,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4723,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4724,学校期别,Ⅱ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4724,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4724,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4725,学校期别,Ⅱ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4725,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4725,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4726,学校期别,Ⅱ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4726,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4726,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4727,学校期别,Ⅱ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4727,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4727,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4728,学校期别,Ⅱ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4728,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4728,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4729,学校期别,Ⅱ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4729,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4729,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4730,学校期别,Ⅱ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4730,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4730,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4731,学校期别,Ⅱ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4731,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4731,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4732,学校期别,Ⅲ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4732,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4732,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4733,学校期别,Ⅲ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4733,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4733,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4734,学校期别,Ⅲ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4734,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4734,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4735,学校期别,Ⅲ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4735,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4735,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4736,学校期别,Ⅲ-a期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4736,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4736,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4737,学校期别,Ⅲ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4737,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4737,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4738,学校期别,Ⅲ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4738,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4738,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4739,学校期别,Ⅲ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4739,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4739,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4740,学校期别,Ⅲ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4740,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4740,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4741,学校期别,Ⅲ-b期,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
4741,JLPT,非必要,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,考过JLPT或EJU者提交已有成绩作参考；无等级、最低分或指定回
4741,考试内容,小论文（60分钟，400～600字）、面试（约15分钟）、书类审查,https://www.komajo.ac.jp/uni/admission/pdf/index/admission_guideline_2027.pdf,11,
```

## 2027 年度募集要项复核｜第 12 批（P1，2026-11-29）

覆盖学校 **長崎総合科学大学、明海大学、大阪学院大学、共立女子大学**，对应现有 18、16、16、15 条。長崎総合科学大学的 EJU 和 JLPT 仅属建议，已有 EJU 的考生可申请免校内数学。该校公开 PDF 的Ⅱ、Ⅲ期若干日期月份出现相互矛盾的记载，先保留系统日期，这两期的相关日期仍待校方核准。明海大学遵照 9 月 15 日公告补入 J.TEST，另区分齿学部、浦安普通学科和グローバル・マネジメント専攻。共立女子大学食物营养学科计入 EJU 化学与生物，日语免试不取消理科要求。页码取要项印刷页码，官网 HTML 留空。

### 長崎総合科学大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
4965,学校期别,Ⅰ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4965,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4965,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4966,学校期别,Ⅰ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4966,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4966,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4967,学校期别,Ⅰ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4967,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4967,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4968,学校期别,Ⅰ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4968,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4968,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4969,学校期别,Ⅰ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4969,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4969,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4970,学校期别,Ⅰ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4970,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4970,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4971,学校期别,Ⅱ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4971,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4971,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4972,学校期别,Ⅱ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4972,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4972,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4973,学校期别,Ⅱ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4973,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4973,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4974,学校期别,Ⅱ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4974,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4974,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4975,学校期别,Ⅱ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4975,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4975,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4976,学校期别,Ⅱ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4976,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4976,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4977,学校期别,Ⅲ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4977,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4977,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4978,学校期别,Ⅲ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4978,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4978,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4979,学校期别,Ⅲ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4979,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4979,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4980,学校期别,Ⅲ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4980,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4980,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4981,学校期别,Ⅲ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4981,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4981,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
4982,学校期别,Ⅲ期,https://www.nias.ac.jp/files/uploads/foreigner.pdf,4,
4982,JLPT,非必要,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,建议考过EJU或JLPT；校方未列JLPT等级、EJU固定回次或最低分
4982,考试内容,日语、数学（数Ⅰ・数A）、面试及最终学历成绩等审查,https://www.nias.ac.jp/files/uploads/foreigner.pdf,7,已参加EJU者出愿时提交成绩通知书复印件可申请免校内数学
```

### 明海大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
1136,学校期别,Ⅰ期,https://www.meikai.ac.jp/03applicant/exam-information/classification/foreigner-sakado/,,
1136,JLPT要求,N2以上取得,https://www.meikai.ac.jp/03applicant/exam-information/classification/foreigner-sakado/,,坂戸校区齿学部；EJU不能代替
1137,学校期别,Ⅱ期,https://www.meikai.ac.jp/03applicant/exam-information/classification/foreigner-sakado/,,
1137,JLPT要求,N2以上取得,https://www.meikai.ac.jp/03applicant/exam-information/classification/foreigner-sakado/,,坂戸校区齿学部；EJU不能代替
1138,学校期别,A日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1138,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1138,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1138,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1138,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1139,学校期别,A日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1139,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1139,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1139,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1139,考试内容,书类审查、日语笔试（符合条件可免）、面试及英语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1140,学校期别,A日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1140,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1140,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1140,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1140,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1141,学校期别,A日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1141,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1141,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1141,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1141,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1142,学校期别,A日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1142,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1142,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1142,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1142,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1143,学校期别,A日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1143,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1143,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1143,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1143,考试内容,书类审查、日语笔试（符合条件可免）、面试及英语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1144,学校期别,A日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30,
1144,EJU科目,不要,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,适用于グローバル・マネジメント専攻的一般A・B日程
1144,EJU指定回,,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1144,EJU分数要求,,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1144,JLPT,非必要,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1144,JLPT要求,,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1144,考试内容,书类审查、讲义理解力测试（记述式）、面试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–31,
1145,学校期别,B日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1145,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1145,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1145,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1145,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1146,学校期别,B日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1146,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1146,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1146,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1146,考试内容,书类审查、日语笔试（符合条件可免）、面试及英语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1147,学校期别,B日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1147,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1147,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1147,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1147,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1148,学校期别,B日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1148,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1148,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1148,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1148,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1149,学校期别,B日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1149,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1149,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1149,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1149,考试内容,书类审查、日语笔试（符合条件可免）、面试及日语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1150,学校期别,B日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25,
1150,EJU指定回,要項上は指定なし（出願時に成績確認書を提出）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,28,EJU为四类认可的日语资格之一；申请表填写受验号、场次及项目分
1150,EJU分数要求,「日本語」200点以上（記述を除く。）,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,25・28,仅选择EJU作出愿资格时适用
1150,JLPT要求,CEFR B1以上（旧証明書はN3 104点以上、N2 90点以上）,https://www.meikai.ac.jp/03applicant/news/20260915/,,JLPT、EJU、BJT 400点以上或J.TEST D级500点以上择一
1150,考试内容,书类审查、日语笔试（符合条件可免）、面试及英语运用能力测试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,26,日语笔试免除为JLPT CEFR B2及以上（N2 112分或N1 100分以上），或J.TEST C级600分以上；后者见校方9月15日公告
1151,学校期别,B日程,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30,
1151,EJU科目,不要,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,适用于グローバル・マネジメント専攻的一般A・B日程
1151,EJU指定回,,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1151,EJU分数要求,,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1151,JLPT,非必要,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1151,JLPT要求,,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–32,
1151,考试内容,书类审查、讲义理解力测试（记述式）、面试,https://www.meikai.ac.jp/03applicant/media/admissions_guide_foreign_2027.pdf,30–31,
```

### 大阪学院大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
4904,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4904,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4904,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4904,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4905,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4905,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4905,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4905,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4906,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4906,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4906,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4906,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4907,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4907,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4907,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4907,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4908,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4908,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4908,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4908,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4909,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4909,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4909,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4909,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4910,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4910,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4910,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4910,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4911,学校期别,前期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4911,EJU指定回,"25年6月回,25年11月回,26年6月回",https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1・3,要项认可2025、2026年度，并要求出愿时已取得成绩；前期2026-10-23截止，11月场尚未举行
4911,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4911,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4912,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4912,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4912,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4913,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4913,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4913,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4914,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4914,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4914,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4915,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4915,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4915,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4916,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4916,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4916,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4917,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4917,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4917,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4918,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4918,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4918,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
4919,学校期别,後期日程,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,1,
4919,JLPT要求,N2相当（同等CEFRレベルの資格を含む）,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3,可替代EJU日语230分（含记述）的出愿资格
4919,考试内容,日语小论文（60分钟、600字以内）、日语个人面试、志望理由书及出愿材料审查,https://www.ogu.ac.jp/admissions/assets/files/admission/download/2027/ryugak_01.pdf,3–4,
```

### 共立女子大学

```csv
系统ID,字段,正确值,来源URL,页码,备注
3567,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3567,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3567,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3567,考试内容,校内日语（可申请免试）、面试、小论文,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3568,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3568,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3568,考试内容,校内日语（可申请免试）、面试、EJU理科（化学及生物）换算成绩,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3569,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3569,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3569,考试内容,校内日语（可申请免试）、面试、EJU理科（化学及生物）换算成绩,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3570,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3570,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3570,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3570,考试内容,校内日语（可申请免试）、面试,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3571,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3571,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3571,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3571,考试内容,校内日语（可申请免试）、面试,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,面试可能安排现场读日文并回答问题
3572,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3572,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3572,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3572,考试内容,校内日语（可申请免试）、面试、小论文,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3573,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3573,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3573,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3573,考试内容,校内日语（可申请免试）、面试、铅笔表现实技,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3574,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3574,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3574,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3574,考试内容,校内日语（可申请免试）、面试、铅笔表现实技,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3575,学校期别,Ⅰ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3575,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3575,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3575,考试内容,校内日语（可申请免试）、面试、铅笔表现实技,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3576,学校期别,Ⅱ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3576,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3576,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3576,考试内容,校内日语（可申请免试）、面试、小论文,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3577,学校期别,Ⅱ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3577,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3577,考试内容,校内日语（可申请免试）、面试、EJU理科（化学及生物）换算成绩,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3578,学校期别,Ⅱ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3578,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3578,考试内容,校内日语（可申请免试）、面试、EJU理科（化学及生物）换算成绩,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3579,学校期别,Ⅱ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3579,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3579,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3579,考试内容,校内日语（可申请免试）、面试,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
3580,学校期别,Ⅱ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3580,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3580,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3580,考试内容,校内日语（可申请免试）、面试,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,面试可能安排现场读日文并回答问题
3581,学校期别,Ⅱ期,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,5,
3581,JLPT要求,CEFR B2レベル以上（校内日本語免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6,也可用近两年EJU日语成绩且达到该回平均分免日语；食物营养学科理科仍必需
3581,EJU分数要求,平均点以上（日本語の学内試験免除）,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6・9,选用EJU日语申请免试时适用；EJU日语成绩有效期两年
3581,考试内容,校内日语（可申请免试）、面试、小论文,https://www.kyoritsu-wu.ac.jp/pdf/exam/undergraduate/yoko_ryugaku.pdf,6–7,
```
