"""检查中文单入口工作台的必需结构、项目分层和本地 Markdown 链接。"""
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
EXCLUDED_PARTS = {"参考资料", ".workbuddy", ".git", "node_modules", "__pycache__"}
PROJECT_PARTS = ("原始资料", "过程稿", "交付成果", "项目文档", "验收记录")
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")

REQUIRED_PATHS = (
    "README.md",
    "AGENTS.md",
    "CODEBUDDY.md",
    "CLAUDE.md",
    ".github/copilot-instructions.md",
    ".gitignore",
    "项目/README.md",
    "知识库/README.md",
    "知识库/知识索引.md",
    "知识库/经验索引.md",
    "知识库/变更日志.md",
    "能力/README.md",
    "能力/技能登记表.local.md",
    "能力/技能盘点.py",
    "模板/知识卡模板.md",
    "模板/技能登记表模板.md",
    "模板/项目模板/README.md",
    "项目/工作台试运行/验收记录/新会话实测.md",
    "参考资料/ai-workbench/README.md",
    "参考资料/ai-workbench/starter/AGENTS.md",
)


def check_required_paths(errors):
    missing = [path for path in REQUIRED_PATHS if not (ROOT / path).exists()]
    errors.extend(f"缺少必需路径：{path}" for path in missing)
    return f"{len(REQUIRED_PATHS) - len(missing)}/{len(REQUIRED_PATHS)} 个必需路径存在"


def check_template_and_projects(errors):
    expected = {"README.md", *PROJECT_PARTS}
    targets = [ROOT / "模板" / "项目模板"]
    targets.extend(path for path in (ROOT / "项目").iterdir() if path.is_dir())
    for project in targets:
        actual = {path.name for path in project.iterdir()}
        for name in sorted(expected - actual):
            errors.append(f"{project.relative_to(ROOT)} 缺少：{name}")
    return f"1 个项目模板和 {len(targets) - 1} 个项目的分层结构"


def iter_markdown_files():
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if not any(part in EXCLUDED_PARTS for part in relative.parts):
            yield path


def check_markdown_links(errors):
    file_count = 0
    link_count = 0
    for source in iter_markdown_files():
        file_count += 1
        text = source.read_text(encoding="utf-8-sig")
        for raw_target in LINK_PATTERN.findall(text):
            target = raw_target.strip()
            if not target or target.startswith("#") or target.startswith("//"):
                continue
            if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            target = unquote(target.split("#", 1)[0])
            if not target:
                continue
            link_count += 1
            candidate = (ROOT / target.lstrip("/")) if target.startswith("/") else (source.parent / target)
            candidate = candidate.resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                errors.append(f"链接越出工作台：{source.relative_to(ROOT)} -> {raw_target}")
                continue
            if not candidate.exists():
                errors.append(f"失效链接：{source.relative_to(ROOT)} -> {raw_target}")
    return f"{file_count} 个 Markdown 文件中的 {link_count} 条本地链接"


def check_single_implementation(errors):
    parallel_dirs = [name for name in ("starter", "projects", "knowledge", "skills", "templates") if (ROOT / name).exists()]
    errors.extend(f"发现根级平行目录：{name}" for name in parallel_dirs)
    rule_files = [
        path for path in ROOT.rglob("AGENTS.md")
        if not any(part in EXCLUDED_PARTS for part in path.relative_to(ROOT).parts)
    ]
    unexpected = [str(path.relative_to(ROOT)) for path in rule_files if path != ROOT / "AGENTS.md"]
    errors.extend(f"发现额外活动规则源：{path}" for path in unexpected)
    adapter = (ROOT / "CODEBUDDY.md").read_text(encoding="utf-8-sig")
    if "@AGENTS.md" not in adapter:
        errors.append("CODEBUDDY.md 未通过 @AGENTS.md 导入唯一核心规则")
    return "无根级英文平行目录，活动 AGENTS.md 仅有一份，CODEBUDDY.md 为导入指针"


def check_privacy_ignores(errors):
    lines = {
        line.strip()
        for line in (ROOT / ".gitignore").read_text(encoding="utf-8-sig").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }
    for pattern in ("/能力/*.local.md", "/.workbuddy/"):
        if pattern not in lines:
            errors.append(f".gitignore 缺少隐私规则：{pattern}")
    return "个人技能正表与平台记忆已配置忽略规则"


def main():
    errors = []
    checks = (
        ("必需路径", check_required_paths),
        ("项目分层", check_template_and_projects),
        ("本地链接", check_markdown_links),
        ("单一实现", check_single_implementation),
        ("隐私忽略", check_privacy_ignores),
    )
    print(f"检查根目录：{ROOT}")
    for name, check in checks:
        before = len(errors)
        detail = check(errors)
        status = "通过" if len(errors) == before else "发现问题"
        print(f"[{status}] {name}：{detail}")
    if errors:
        print("\n问题清单：")
        for error in errors:
            print(f"- {error}")
        print(f"\n自检未通过：{len(errors)} 个问题。")
        return 1
    print("\n自检通过：5 组检查，0 个问题。")
    print("未覆盖：需新建对话实测规则自动加载与项目接续，以及用户真实业务项目认可。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
