from pathlib import Path
import unittest


SKILL_ROOT = Path(__file__).resolve().parents[1]
SKILL_TEXT = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
OPENAI_YAML_TEXT = (SKILL_ROOT / "agents" / "openai.yaml").read_text(
    encoding="utf-8"
)
IMAGE_TEXT = (SKILL_ROOT / "references" / "image-generation.md").read_text(
    encoding="utf-8"
)
PROMPT_FORMATS_TEXT = (
    SKILL_ROOT / "references" / "prompt-formats.md"
).read_text(encoding="utf-8")
PERFORMANCE_TEXT = (
    SKILL_ROOT / "references" / "character-performance.md"
).read_text(encoding="utf-8")
VIDEO_TEXT = (SKILL_ROOT / "references" / "video-generation.md").read_text(
    encoding="utf-8"
)
STORYBOARD_TEXT = (
    SKILL_ROOT / "references" / "storyboard-generation.md"
).read_text(encoding="utf-8")
VISUAL_COMPOSITION_TEXT = (
    SKILL_ROOT / "references" / "visual-composition-and-color.md"
).read_text(encoding="utf-8")
CAMERA_TEXT = (SKILL_ROOT / "references" / "camera-language.md").read_text(
    encoding="utf-8"
)
SEEDANCE_TEXT = (SKILL_ROOT / "references" / "seedance-2-5.md").read_text(
    encoding="utf-8"
)


class PromptCrafterContractTests(unittest.TestCase):
    def test_prompt_is_the_confirmation_screen_not_a_hidden_generation_step(self) -> None:
        for fragment in (
            "本轮仍只展示实际准备使用的完整提示词并停止",
            "只有用户随后明确确认",
            "才能原样执行",
            "提示词发生变化时重新展示并等待确认",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

        self.assertIn("完整展示后停止，等待我确认", OPENAI_YAML_TEXT)

    def test_direction_comparison_is_an_explicit_stopping_stage(self) -> None:
        for fragment in (
            "成品类型确定后，再选择当前输出阶段",
            "只有用户明确要求先看候选",
            "候选必须改变产生结果的机制",
            "此阶段不写完整提示词",
            "未选和被否定方向退出活动输入",
            "不提前生成完整版本",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

    def test_source_roles_prevent_generated_context_from_becoming_fact(self) -> None:
        for fragment in (
            "可直接观察的事实",
            "当前结果的确认内容",
            "按需语境",
            "历史候选与生成文本",
            "不因出现次数多、写在页面上或与素材表面呼应就升级为事实",
            "不据此推导人物性格、背景题材、动作、剧情或全局配色",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

    def test_rejected_content_only_locates_the_failed_decision(self) -> None:
        for fragment in (
            "只用于定位最早错误判断",
            "不把失败内容改名、换景或概括后重新放回候选",
            "才保留一句最短限制",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

    def test_character_environment_and_first_frame_contracts_are_active(self) -> None:
        for fragment in (
            "让人物、环境与画面用途共同成立",
            "不让小面积颜色为了“统一画面”扩散成全局染色",
            "生产参考图作为图生视频的首帧",
            "首帧只显示当前时刻",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMAGE_TEXT)

    def test_reference_visibility_and_abstraction_are_explicit(self) -> None:
        for fragment in (
            "只在输入端提供视觉真源",
            "以完整照片或可辨裁切进入成品",
            "直接编辑原图则以现有画面为底图",
            "不能同时把同一张图写成画外参考和画内元素",
            "必须保留的少数视觉锚点",
            "可以删去、合并或重构的其余信息",
            "用户把抽象方案交给下游 AI 时",
            "不套固定保留比例",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMAGE_TEXT)

    def test_code_implementation_reference_stays_a_final_visual(self) -> None:
        for fragment in (
            "代码实现参考视觉",
            "仍然先服务观看者",
            "提示词只描述这件成品本身",
            "幕后实现语境属于 Prompt Crafter 的内部判断",
            "不以排除备选工具或格式的句子出现",
            "只有目标平台确认会读取链接时，URL 才能承担素材输入",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

        for fragment in (
            "是最终视觉的专用模式，不是第三种图像合同",
            "提示词直接描述观众最终看到的成品",
            "第一眼应看见什么由成品目标决定",
            "不要为了方便实现而自动加入网格、卡片阵列、线框风格、固定区域占比或逐项坐标",
            "不能用一个未经确认可读取的 URL 代替素材本身",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMAGE_TEXT)

    def test_generic_prompts_consume_context_without_a_fill_in_form(self) -> None:
        for fragment in (
            "“通用提示词”本身不等于变量模板",
            "直接读取这些输入并自行完成开放判断的上下文感知指令",
            "不改造成待用户填写的变量",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

        for fragment in (
            "用户只说“通用提示词”",
            "不建立待用户逐项填写的输入表单",
            "不自动意味着占位符",
            "不让用户重新逐项填写",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, PROMPT_FORMATS_TEXT)

    def test_internal_checks_do_not_become_downstream_retry_workflows(self) -> None:
        for fragment in (
            "Prompt Crafter 自身的检查留在提示词外",
            "不是下游任务的一部分",
            "自检、评分、重试、重新生成或自动修复",
            "自身的分类、检查和设计级静态测试不作为默认交付内容",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

        for fragment in (
            "不以排除项、检查步骤或返工动作写给图像模型",
            "Prompt Crafter 交付前自查",
            "不是图像模型的任务",
            "自检、评分、重试、重新生成或自动修复流程",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, IMAGE_TEXT)

    def test_performance_uses_confirmed_character_evidence(self) -> None:
        for fragment in (
            "只读取用户当前确认、项目真源或素材能够直接支持的内容",
            "不能单独证明人物性格或惯用动作",
            "先由画面用途、当前事件、身体状态",
            "不作为所有人物的默认张力姿势",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, PERFORMANCE_TEXT)

    def test_simple_natural_actions_preserve_user_abstraction(self) -> None:
        for fragment in (
            "普通动作本身不构成人物表演需求",
            "保持用户原本的描述层级",
            "不把“自然”拆成身体部位、受力、惯性、联动或形变说明",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

        for fragment in (
            "按用户原本的概括层级写出行动者、动作和必要结束状态",
            "让视频模型决定身体怎样协调以及次级部件怎样响应",
            "不把成片的后续用途或另一个系统待解决的问题变成编舞",
            "不为证明“自然”而逐项加入",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, VIDEO_TEXT)

    def test_video_modes_remain_observably_distinct(self) -> None:
        for fragment in (
            "分工明确的多模态参考",
            "既有视频编辑",
            "双视频桥接",
            "续写只增加尾部内容",
            "编辑会改变指定的原视频范围",
            "只生成连接两者的中间片段",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT + VIDEO_TEXT)

    def test_seedance_route_and_version_boundary_are_explicit(self) -> None:
        for fragment in (
            "目标平台明确为即梦 Seedance 2.5",
            "references/seedance-2-5.md",
            "用户要求其它版本、当前版或最新版时",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

    def test_seedance_contract_preserves_exact_mode_differences(self) -> None:
        for fragment in (
            "4-30 秒",
            "30-180 秒",
            "来源视频不超过 30 秒",
            "当前结果总时长不超过 30 秒",
            "最终最长 60 秒",
            "本轮提示词只控制新增片段",
            "最多 30 张图片",
            "最多 10 个视频且视频总时长不超过 30 秒",
            "最多 10 个音频且音频总时长不超过 30 秒",
            "@图片N",
            "@视频N",
            "@音频N",
            "音频可以单独作为输入",
            "两段原视频保持不变",
            "粗颗粒度白模",
            "细颗粒度白模",
            "移除背景音乐，保留原有人声、环境音、动作音效、画面和字幕",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SEEDANCE_TEXT)

    def test_seedance_values_do_not_leak_into_generic_video_methods(self) -> None:
        generic_text = VIDEO_TEXT + STORYBOARD_TEXT
        for fragment in ("Seedance 2.5", "30-180 秒", "@图片N", "最终最长 60 秒"):
            with self.subTest(fragment=fragment):
                self.assertNotIn(fragment, generic_text)

    def test_low_fidelity_storyboards_do_not_override_final_sources(self) -> None:
        for fragment in (
            "低保真分镜只负责结构",
            "镜头顺序、构图、主体位置、姿态、动作阶段、空间关系和切镜关系",
            "不能把低保真分镜的简化外观、空白背景和临时配色当成最终设计",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, STORYBOARD_TEXT)

    def test_visual_composition_and_color_has_one_route_and_real_consumers(self) -> None:
        for fragment in (
            "references/visual-composition-and-color.md",
            "视觉中心、主构图骨架、前中后景关系和颜色职责",
            "素材已经负责且用户没有要求改变时沿用素材",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, SKILL_TEXT)

        for fragment in (
            "场景内画框",
            "尺度对比",
            "中轴关系",
            "对角关系",
            "弧线或 S 形动线",
            "远处通常降低饱和度与明暗反差",
            "不是所有“高级感”的默认色板",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, VISUAL_COMPOSITION_TEXT)

        for consumer_text in (IMAGE_TEXT, VIDEO_TEXT, STORYBOARD_TEXT):
            with self.subTest(consumer=consumer_text[:30]):
                self.assertIn("主流程已经确定构图与色彩方案", consumer_text)

        self.assertIn("主流程已经确定视觉中心和主构图骨架", CAMERA_TEXT)


if __name__ == "__main__":
    unittest.main()
