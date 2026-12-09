"""Deterministic, self-contained Roo architecture visuals from reviewed JSON facts."""
import html
import json
import re
import textwrap
from pathlib import Path

BASE = "roo-architecture"
SOURCES = ("observed-architecture.json", "custom-modes.example.json")


def _load(root, name):
    path = root / BASE / name
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError:
        raise ValueError("Roo visual source leaves the repository: " + name) from None
    return json.loads(path.read_text(encoding="utf-8"))


def visual_model(observed, custom):
    """Build a Roo-only view; keep external bridge evidence in the source appendix."""
    def get(path):
        value = observed
        try:
            for part in path.split("."):
                value = value[int(part)] if isinstance(value, list) else value[part]
        except (KeyError, IndexError, TypeError, ValueError):
            raise ValueError("Roo visual source is missing required evidence: " + path) from None
        return value

    for path in ("roo_version", "checked_at", "scope", "settings.apiProvider", "settings.apiModelId",
                 "settings.mode", "settings.autoApprovalEnabled", "settings.alwaysAllowWrite",
                 "settings.alwaysAllowExecute", "settings.alwaysAllowModeSwitch", "settings.alwaysAllowSubtasks",
                 "configured_mcp_server_names", "installed_source_evidence", "builtin_modes", "custom_modes",
                 "model_metadata_caveat", "core_module_map", "mode_resolution", "mode_profile_mapping",
                 "task_persistence", "architecture_scope"):
        get(path)
    if not get("installed_source_evidence"):
        raise ValueError("Roo visuals require installed source fingerprints")
    examples = custom.get("customModes")
    if not isinstance(examples, list) or {m["slug"] for m in examples} != {m["slug"] for m in get("custom_modes")}:
        raise ValueError("Custom mode examples must match the observed mode slugs")
    modules = {entry["id"]: index for index, entry in enumerate(get("core_module_map"))}
    for name in ("activation", "context", "host", "webview", "modes", "prompt", "task", "filter", "execute", "history", "checkpoint"):
        if name not in modules:
            raise ValueError("Roo core module evidence is missing: " + name)

    def fact(label, path):
        return {"label": label, "value": get(path), "source": "observed-architecture.json", "path": path}

    def module(name):
        return fact("Module / symbol / bundle line", "core_module_map." + str(modules[name]))

    def node(key, label, sub, summary, facts, note="", state="observed"):
        return {"id": key, "label": label, "sub": sub, "state": state, "summary": summary,
                "facts": facts, "note": note,
                "evidence": "; ".join(item["path"] for item in facts if item["path"].startswith("core_module_map")) or facts[0]["path"]}

    nodes = [
        node("extension", "VS Code extension", "activate → ContextProxy",
             "Extension activation khởi tạo state proxy và host của Roo trong VS Code.",
             [module("activation"), module("context"), fact("Config state", "task_persistence.config_state")],
             "Source đã rà; không thay đổi cấu hình hoặc chạy task mới trong lần kiểm."),
        node("webview", "ClineProvider + UI", "React webview / message bridge",
             "ClineProvider nối extension host với webview và bộ xử lý message có kiểu.",
             [module("host"), module("webview")],
             "Có UI/host chưa chứng minh model request hay quyền công cụ đang hoạt động."),
        node("modes", "Mode + system prompt", "Resolver → SYSTEM_PROMPT",
             "Mode resolver lấy định nghĩa theo slug; prompt builder ghép chỉ dẫn của mode.",
             [module("modes"), module("prompt"), fact("Mode resolution", "mode_resolution")],
             "Project .roomodes ưu tiên global custom modes rồi built-in; cấu hình project hiện tại chưa được inspect."),
        node("context", "Conversation context", "History + prompt cho Task",
             "Task dùng bối cảnh hội thoại và prompt; conversation và UI history được lưu riêng.",
             [module("prompt"), module("task"), fact("Conversation file", "task_persistence.conversation_file"),
              fact("UI file", "task_persistence.ui_file")],
             "Lần rà không đọc nội dung hội thoại hoặc dữ liệu task thật."),
        node("roo", "Task engine", "Task · request · tool loop",
             "Task điều khiển vòng gọi model, nhận phản hồi và tiếp tục với kết quả công cụ.",
             [module("task"), fact("Phiên bản Roo", "roo_version"), fact("Mode được lưu", "settings.mode"),
              fact("Phạm vi kiểm", "scope")],
             "Một host với nhiều mode; không có bằng chứng bảy agent/model chạy độc lập song song."),
        node("provider", "AIShop / model", str(get("settings.apiModelId")),
             "Task gọi provider/model được cấu hình. Đổi mode có cơ chế map API profile riêng.",
             [fact("Provider", "settings.apiProvider"), fact("Model field", "settings.apiModelId"),
              fact("Mode → API profile", "mode_profile_mapping"), fact("Model / pricing caveat", "model_metadata_caveat")],
             "Mapping thực tế chưa đọc; không suy mọi mode cùng model hoặc lần đổi mode nào cũng đổi model. Giá cache 0 chưa chứng minh miễn phí."),
        node("tools", "Tool filter + approval", "filter-tools / validation",
             "Tool filter theo mode và presentAssistantMessage xử lý kiểm tra/approval trước thực thi.",
             [module("filter"), module("execute"), fact("Auto approval", "settings.autoApprovalEnabled"),
              fact("Cho ghi", "settings.alwaysAllowWrite"), fact("Cho execute", "settings.alwaysAllowExecute")],
             "Nhóm read không biến cả workflow thành chỉ đọc; phải xét mode switch, subtasks và approval."),
        node("workspace", "Tools / workspace", "Thực thi → tool result",
             "Host thực thi tool theo mode/quyền và đưa kết quả trở lại Task; model không tự chạy lệnh trên máy.",
             [module("execute"), fact("Lệnh được phép", "settings.allowedCommands"),
              fact("MCP servers đã cấu hình", "configured_mcp_server_names")],
             "Flag MCP có sẵn chưa chứng minh có MCP server. Artifact vẫn cần kiểm và nghiệm thu."),
        node("state", "History / checkpoints", "TaskHistoryStore · Git shadow",
             "Task history và checkpoint lưu dấu vết task; các tệp conversation/UI/history có vai trò riêng.",
             [module("history"), module("checkpoint"), fact("Task persistence", "task_persistence")],
             "Source/cấu hình lưu không phải bằng chứng runtime thành công hôm nay."),
    ]
    by_id = {item["id"]: item for item in nodes}
    loop_nodes = [
        dict(by_id["context"], label="1 · Prompt + context"),
        dict(by_id["provider"], id="request", label="2 · Provider request"),
        node("response", "3 · Model response", "Text / tool call → Task",
             "Phản hồi trở lại Task; tool call là đề nghị để host kiểm và thực thi.",
             [module("task"), fact("Runtime request", "model_metadata_caveat.runtime_resolved_request")],
             "Sơ đồ mô tả source; không có request capture mới trong lần kiểm.", "concept"),
        dict(by_id["tools"], label="4 · Filter + approval"),
        dict(by_id["workspace"], id="execute", label="5 · Tool → result"),
        dict(by_id["state"], id="feedback", label="6 · Lưu / cập nhật context"),
    ]
    lifecycle_nodes = [
        node("parent", "Task cha", "Task đang xử lý yêu cầu",
             "Task cha có mode, hội thoại và vòng xử lý của chính task đó.",
             [module("task"), fact("Conversation file", "task_persistence.conversation_file")]),
        node("delegate", "new_task", "Giao phần việc cho task con",
             "Công cụ new_task chuyển phần việc sang task con và mode được chọn; đây không phải tạo một model mới.",
             [module("task"), module("host"), fact("Cho subtasks", "settings.alwaysAllowSubtasks")],
             "Quyền mode/tool và cấu hình tiếp theo vẫn phải được xét riêng."),
        node("paused", "Cha chờ task con", "Tạm dừng lượt làm của cha",
             "Luồng cha/con giữ task cha để có thể mở lại khi task con trả kết quả.",
             [module("task"), module("host")],
             "Đây là quan hệ task, không phải bằng chứng nhiều agent chạy song song.", "concept"),
        node("child", "Task con", "Mode + context của task con",
             "Task con thực hiện phần việc được giao trong Roo, dùng mode/quyền được chọn.",
             [module("task"), fact("Mode/profile mapping", "mode_profile_mapping")],
             "Mapping API profile thực tế chưa được đọc; không gán mặc định model riêng cho từng task."),
        node("completion", "Kết quả task con", "Hoàn tất phần việc được giao",
             "Kết quả task con được chuyển về luồng mở lại task cha; người dùng vẫn cần nghiệm thu đầu ra.",
             [module("task"), module("host")],
             "Đây là lifecycle core Roo; không đồng nhất với file status/completion result của receiver."),
        node("reopen", "Mở lại task cha", "Nhận kết quả → tiếp tục",
             "Host mở lại task cha với kết quả task con để Task tiếp tục vòng làm việc.",
             [module("host"), module("task"), fact("History store", "task_persistence.history_store")],
             "Luồng source không chứng minh bảy task/agent đang chạy độc lập.")]
    modes = []
    names = {"architect": "Architect", "code": "Code", "ask": "Ask", "debug": "Debug", "orchestrator": "Orchestrator"}
    for index, mode in enumerate(get("builtin_modes")):
        modes.append({"id": "mode-" + mode["slug"], "slug": mode["slug"], "label": names.get(mode["slug"], mode["slug"]),
                      "kind": "builtin", "groups": mode["groups"], "source": "observed-architecture.json",
                      "path": "builtin_modes." + str(index)})
    for index, mode in enumerate(examples):
        modes.append({"id": "mode-" + mode["slug"], "slug": mode["slug"], "label": mode["name"], "kind": "custom",
                      "groups": mode["groups"], "source": "custom-modes.example.json", "path": "customModes." + str(index),
                      "definition": mode})
    return {"observed": observed, "custom": custom, "nodes": nodes, "modes": modes,
            "overview_edges": [["extension", "webview"], ["webview", "modes"], ["modes", "roo"], ["context", "roo"],
                               ["roo", "provider", "both"], ["roo", "tools"], ["tools", "workspace"], ["workspace", "roo"], ["roo", "state", "both"]],
            "loop_nodes": loop_nodes, "loop_edges": [["context", "request"], ["request", "response"], ["response", "tools"],
                                                     ["tools", "execute"], ["execute", "feedback"], ["feedback", "context"]],
            "lifecycle_nodes": lifecycle_nodes, "lifecycle_edges": [["parent", "delegate"], ["delegate", "paused"], ["paused", "child"],
                                                                   ["child", "completion"], ["completion", "reopen"], ["reopen", "parent"]],
            "mode_switch_evidence": fact("Mode → API profile", "mode_profile_mapping"),
            "mode_resolution_evidence": fact("Mode resolution", "mode_resolution"),
            "counts": {"builtin": len(get("builtin_modes")), "custom": len(examples)}}

def render_overview_svg(model):
    """Render only the Roo-core nodes and relationships from the visual model."""
    observed, nodes = model["observed"], model["nodes"]
    escape = lambda value: html.escape(str(value), quote=True)
    rows = (len(nodes) + 2) // 3
    height = 110 + rows * 180 + 105
    positions = {node["id"]: (28 + (index % 3) * 340, 110 + (index // 3) * 180)
                 for index, node in enumerate(nodes)}
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="' + str(height) + '" viewBox="0 0 1040 ' + str(height) + '" role="img" aria-labelledby="title desc">',
             '<title id="title">Nội bộ Roo trong VS Code</title>',
             '<desc id="desc">Extension và webview, mode/prompt/context, task engine, provider/model, approval/tools và dữ liệu đầu ra. Bản tham chiếu source, không phải runtime live.</desc>',
             '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#576f85"/></marker></defs>',
             '<rect width="1040" height="' + str(height) + '" fill="#f7f9fc"/>',
             '<g font-family="system-ui,-apple-system,Segoe UI,sans-serif" fill="#172f46">',
             '<text x="28" y="40" font-size="27" font-weight="700">Roo trong VS Code · các khối nội bộ</text>',
             '<text x="28" y="72" font-size="17">Source/settings · Roo ' + escape(observed["roo_version"]) + ' · ' + escape(str(observed["checked_at"])[:10]) + ' · Không phải live</text>']
    for index, edge in enumerate(model["overview_edges"]):
        ax, ay = positions[edge[0]]
        bx, by = positions[edge[1]]
        if ay == by and bx > ax and bx - ax == 340:
            path = "M %d %d H %d" % (ax + 288, ay + 60, bx)
        elif ax == bx and abs(by - ay) == 180:
            path = "M %d %d V %d" % (ax + 144, ay + (120 if by > ay else 0), by + (0 if by > ay else 120))
        elif abs(by - ay) == 180:
            start_y, end_y = ay + (120 if by > ay else 0), by + (0 if by > ay else 120)
            lane = (start_y + end_y) // 2 + (index % 3 - 1) * 6
            path = "M %d %d V %d H %d V %d" % (ax + 144, start_y, lane, bx + 144, end_y)
        elif ay == by:
            lane = ay + 140 + (index % 3) * 7
            path = "M %d %d V %d H %d V %d" % (ax + 144, ay + 120, lane, bx + 144, by + 120)
        else:
            lane = 1020 - (index % 3) * 7
            path = "M %d %d H %d V %d H %d" % (ax + 288, ay + 60, lane, by + 60, bx + 288)
        parts.append('<path d="' + path + '" fill="none" stroke="#576f85" stroke-width="2" marker-end="url(#arrow)"' + (' marker-start="url(#arrow)"' if len(edge) > 2 and edge[2] == "both" else '') + '/>')
    for node in nodes:
        x, y = positions[node["id"]]
        dashed = node["state"] in ("unknown", "absent")
        parts.append('<g data-node="' + escape(node["id"]) + '"><rect x="' + str(x) + '" y="' + str(y) + '" width="288" height="120" rx="12" fill="' + ('#fff6e5' if dashed else '#ffffff') + '" stroke="' + ('#9a6520' if dashed else '#456b89') + '" stroke-width="1.5"' + (' stroke-dasharray="7 5"' if dashed else '') + '/>')
        titles = textwrap.wrap(node["label"], width=25)[:2]
        for line, title in enumerate(titles):
            parts.append('<text x="' + str(x + 17) + '" y="' + str(y + 35 + line * 24) + '" font-size="21" font-weight="700">' + escape(title) + '</text>')
        for line, subtitle in enumerate(textwrap.wrap(node["sub"], width=32)[:2]):
            parts.append('<text x="' + str(x + 17) + '" y="' + str(y + 82 + line * 19) + '" font-size="16">' + escape(subtitle) + '</text>')
        parts.append('</g>')
    footer = 110 + rows * 180
    counts = model["counts"]
    parts.extend(['<text x="28" y="' + str(footer + 14) + '" font-size="18" font-weight="650">' + str(counts["builtin"]) + ' built-in + ' + str(counts["custom"]) + ' custom = ' + str(len(model["modes"])) + ' mode · một host Roo</text>',
                  '<path d="M28 ' + str(footer + 43) + ' H76" stroke="#576f85" stroke-width="2" marker-end="url(#arrow)"/><text x="90" y="' + str(footer + 49) + '" font-size="16">Quan hệ đọc từ source / cấu hình; không phải trace runtime</text>',
                  '<text x="28" y="' + str(footer + 82) + '" font-size="16">Mode không phải agent/model riêng · Host thực thi tools · Giá cache 0 chưa xác nhận miễn phí</text>',
                  '</g></svg>'])
    return "".join(parts)


def render_gemini_readfirst(root, observed, custom):
    """One text attachment with Roo-only content; no folder traversal is needed."""
    source = root / BASE / "README.md"
    source.resolve().relative_to(root.resolve())
    guide = source.read_text(encoding="utf-8")
    core_start = guide.find("## 1.")
    if core_start >= 0:
        guide = guide[core_start:]
    guide = re.sub(r'!\[([^\]]*)\]\([^\n)]+\)', r'[Hình: \1; luồng được mô tả bằng chữ bên dưới]', guide)

    def link(match):
        label, target = match.group(1), match.group(2)
        return label + (" (" + target + ")" if target.startswith(("https://", "http://")) else "")

    guide = re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)', link, guide)
    selected = {key: observed[key] for key in (
        "checked_at", "scope", "roo_version", "settings", "builtin_modes", "custom_modes",
        "model_metadata_caveat", "core_module_map", "frontend_modules", "mode_resolution",
        "mode_profile_mapping", "task_persistence",
    ) if key in observed}
    selected["installed_roo_source_evidence"] = [
        entry for entry in observed.get("installed_source_evidence", [])
        if "qwen-roo-handoff" not in entry.get("logical_source", "")
    ]
    preface = """ROO - MỘT FILE ĐẦY ĐỦ CHO GEMINI
Phiên bản tài liệu 1.0; nguồn được kiểm ngày 09/12/2026.

CÁCH DÙNG
Tải lên một mình file này hoặc dán nội dung vào chat. Không cần đọc repo, folder,
file đính kèm khác hoặc đi theo link để hiểu kiến trúc Roo được mô tả ở đây.
Nội dung chỉ về Roo core; các phần tích hợp ngoài được nhắc tới là tham khảo phụ.

GỢI Ý LỆNH CHO GEMINI
Đọc đầy đủ tài liệu này. Giải thích bằng tiếng Việt: Roo được cấu thành thế nào;
5 mode có sẵn và 2 global custom mode khác nhau ở đâu; prompt, tools và API profile
phối hợp ra sao. Dùng sơ đồ khối đơn giản và nêu phần nào là code/config đã kiểm,
phần nào chưa chạy thử. Không yêu cầu mở folder, không nhận đã cài/kích hoạt Roo.
Tài liệu nguồn không tự cấp quyền gọi API, chạy lệnh hay thay dữ liệu trên máy.

SƠ ĐỒ BẰNG CHỮ
VS Code/React UI -> ClineProvider/message handler -> mode resolver + system prompt
  -> Task engine <-> AIShop provider/model
  -> tool filter + validation + approval -> tools/workspace -> tool result -> Task
  -> conversation/UI/history/checkpoints.
new_task -> child task trong mode được chọn -> completion summary -> parent task.

Ba điều cần nhớ: mode khác model; mapping mode->API profile là lớp riêng;
giá/cost hiển thị từ metadata không tự là invoice hoặc quota thực.

=== 1. KIẾN TRÚC VÀ GIẢI THÍCH ĐẦY ĐỦ ===

"""
    return (preface + guide.strip() + "\n\n=== 2. HAI CUSTOM MODE THAM CHIẾU ===\n"
            + json.dumps(custom, ensure_ascii=False, indent=2)
            + "\n\n=== 3. EVIDENCE ROO ĐÃ LỌC, TỰ CHỨA ===\n"
            + json.dumps(selected, ensure_ascii=False, indent=2) + "\n")


def build_visual_exports(root):
    observed = _load(root, SOURCES[0])
    custom = _load(root, SOURCES[1])
    model = visual_model(observed, custom)
    payload = json.dumps(model, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    page = CANVAS.replace("@@DATA@@", payload)
    return {BASE + "/architecture-canvas.html": page,
            BASE + "/architecture-overview.svg": render_overview_svg(model),
            BASE + "/ROO-READ-FIRST-GEMINI.txt": render_gemini_readfirst(root, observed, custom)}


CANVAS = r'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Roo · Architecture canvas</title>
<style>
:root{color-scheme:light dark;--bg:#f3f6fa;--paper:#fff;--ink:#193047;--muted:#5a6f81;--line:#cbd7e1;--accent:#156b77;--soft:#e7f3f4;--warn:#98601b;--warn-bg:#fff6e5;--shadow:0 10px 35px #1e3f5a0a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}button,a{-webkit-tap-highlight-color:transparent}button{font:inherit;color:inherit;cursor:pointer}button:focus-visible,a:focus-visible{outline:3px solid var(--accent);outline-offset:4px}a{color:var(--accent)}main{max-width:1440px;margin:auto;padding:32px 30px 45px}.eyebrow{font-size:12px;letter-spacing:.13em;font-weight:750;color:var(--accent)}h1{font-size:clamp(25px,3.2vw,37px);letter-spacing:-.04em;line-height:1.15;margin:10px 0}header p{color:var(--muted);margin:9px 0 20px;max-width:850px}.topline{display:flex;justify-content:space-between;gap:15px;align-items:center}.snapshot{font-size:12px;color:var(--muted)}.snapshot:before{content:'◷ ';color:var(--accent)}nav{display:flex;gap:7px;flex-wrap:wrap;padding:6px;background:var(--paper);border:1px solid var(--line);border-radius:12px;margin:23px 0 24px;width:max-content;max-width:100%}nav button{border:0;background:transparent;border-radius:7px;padding:10px 17px;min-height:44px;font-size:14px;font-weight:650}nav button[aria-selected=true]{background:var(--ink);color:var(--paper)}.view-heading{display:flex;justify-content:space-between;gap:14px;align-items:center;margin-bottom:15px}h2{font-size:21px;line-height:1.3;margin:0 0 4px}.sub{font-size:14px;color:var(--muted);margin:0}.legend{display:flex;gap:14px;font-size:12px;color:var(--muted);flex-wrap:wrap}.legend span:before{content:'';display:inline-block;width:21px;border-top:2px solid var(--muted);margin:0 6px 3px 0}.legend span:last-child:before{border-top-style:dashed;border-color:var(--warn)}.layout{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:20px;align-items:start}.board{min-width:0;border:1px solid var(--line);border-radius:16px;background:var(--paper);box-shadow:var(--shadow);overflow:hidden}.board-label{padding:15px 21px 0;color:var(--muted);font-size:12px;font-weight:650;letter-spacing:.04em}.diagram{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:43px 30px;padding:27px 29px 29px 21px;min-width:0}.wires{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}.wires>path{fill:none;stroke:var(--muted);stroke-width:1.6;opacity:.7}.wires>path.dashed{stroke:var(--warn);stroke-dasharray:6 5}.node{position:relative;z-index:1;min-width:0;min-height:117px;background:var(--paper);border:1px solid var(--line);border-radius:11px;text-align:left;padding:14px 13px;display:flex;flex-direction:column;justify-content:center;gap:6px;box-shadow:0 2px 6px #132f4310;transition:border-color .15s,box-shadow .15s}.node:hover{border-color:var(--accent)}.node[aria-pressed=true]{border:2px solid var(--accent);padding:13px 12px;background:var(--soft);box-shadow:0 0 0 3px color-mix(in srgb,var(--accent) 9%,transparent)}.node.unknown,.node.absent{border-style:dashed;border-color:var(--warn);background:var(--warn-bg)}.node strong{font-size:15px;line-height:1.35;overflow-wrap:anywhere}.node small{font-size:12px;color:var(--muted);overflow-wrap:anywhere}.state{font-size:12px;letter-spacing:.03em;font-weight:650;color:var(--accent)}.unknown .state,.absent .state{color:var(--warn)}.board-note{border-top:1px solid var(--line);padding:14px 21px;color:var(--muted);font-size:13px;margin:0}.inspector{border:1px solid var(--line);border-radius:16px;padding:22px;background:var(--paper);min-width:0}.inspector .state{font-size:12px}.inspector h3{font-size:21px;margin:8px 0;line-height:1.3}.inspector p{font-size:14px;margin:10px 0 15px}.facts{margin:18px 0 0}.facts dt{font-size:12px;color:var(--muted);margin:15px 0 4px;font-weight:650}.facts dd{margin:0;font-size:13px;white-space:pre-wrap;overflow-wrap:anywhere;max-height:170px;overflow:auto;border-left:2px solid var(--line);padding-left:10px}.source-path{display:block;color:var(--muted);font:12px/1.5 ui-monospace,monospace;margin-top:5px;overflow-wrap:anywhere}.notice{border-left:3px solid var(--warn);padding:10px 12px;background:var(--warn-bg);font-size:13px!important}.evidence{font-size:12px!important;color:var(--muted);border-top:1px solid var(--line);padding-top:14px}.evidence code{overflow-wrap:anywhere;word-break:break-word}.evidence a{display:inline-block;margin-top:8px}.mode-groups{padding:20px;display:grid;gap:22px}.mode-group-title{font-size:13px;color:var(--muted);font-weight:650;margin:0 0 10px}.mode-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.mode-grid .node{min-height:139px}.group-pill{overflow-wrap:anywhere;display:inline-block;font-size:12px;color:var(--muted);font-family:ui-monospace,monospace}.loop .diagram{grid-template-columns:repeat(2,minmax(0,1fr))}.view[hidden]{display:none}.flow-caption{font-size:12px;color:var(--muted);padding:0 20px 13px}footer{display:flex;justify-content:space-between;gap:15px;flex-wrap:wrap;font-size:12px;color:var(--muted);padding:21px 0}footer a{margin-right:15px}.branch-tag{color:var(--warn);font-weight:650}.compact .node{min-height:102px}.inspector-empty{font-size:14px;color:var(--muted)}
@media(prefers-color-scheme:dark){:root{--bg:#101a25;--paper:#172432;--ink:#e0eaf3;--muted:#a5b6c6;--line:#385062;--accent:#7ed0d2;--soft:#153d45;--warn:#edbc79;--warn-bg:#352c21;--shadow:none}nav button[aria-selected=true]{background:#d9e7f0;color:#122737}}
@media(max-width:1100px){.layout{grid-template-columns:1fr}.inspector{padding:20px}.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 22px}.fact-row{min-width:0}.view-heading{align-items:start}.snapshot{max-width:240px}}
@media(max-width:800px){main{padding:24px 20px}.diagram{grid-template-columns:repeat(2,minmax(0,1fr));gap:30px 25px}.mode-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.topline{align-items:start}.legend{max-width:220px}.node{min-height:108px}.state{font-size:12px}}
@media(max-width:480px){main{padding:20px 12px}h1{font-size:27px}.topline{display:block}.snapshot{margin-top:10px;max-width:none}nav{width:100%;gap:3px}nav button{flex:1 0 43%;padding:9px 6px}.view-heading{display:block}.legend{max-width:none;margin-top:12px}.diagram,.loop .diagram,.mode-grid{grid-template-columns:1fr}.diagram{padding:22px 29px 22px 17px;gap:27px}.node{min-height:105px}.facts{display:block}.mode-groups{padding:17px}.mode-grid .node{min-height:118px}.inspector{padding:18px}.board-note{padding:13px 17px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head><body><main>
<header><div class="topline"><div class="eyebrow">ROO / ARCHITECTURE REFERENCE</div><div class="snapshot" id="snapshot"></div></div><h1>Một host. Bảy mode. Ranh giới rõ ràng.</h1><p>Chọn một khối để đọc dữ kiện, nguồn và điều chưa được chứng minh. Sơ đồ mô tả source/cấu hình đã rà; không kết nối hệ thống đang chạy.</p></header>
<nav role="tablist" aria-label="Chọn sơ đồ kiến trúc"><button role="tab" id="tab-overview" data-view="overview" aria-controls="view-overview" aria-selected="true">Overview</button><button role="tab" id="tab-modes" data-view="modes" aria-controls="view-modes" aria-selected="false" tabindex="-1">7 Modes</button><button role="tab" id="tab-loop" data-view="loop" aria-controls="view-loop" aria-selected="false" tabindex="-1">Tool loop</button><button role="tab" id="tab-lifecycle" data-view="lifecycle" aria-controls="view-lifecycle" aria-selected="false" tabindex="-1">Task lifecycle</button></nav>
<div id="views"></div>
<footer><span>Offline · bản tham chiếu tĩnh, không phải dashboard live</span><span><a href="README.md">Tài liệu kiến trúc</a><a href="observed-architecture.json">JSON nguồn</a><a href="custom-modes.example.json">Custom modes</a><a href="architecture-overview.svg">SVG tổng quan</a><a href="handoff-reference.md">Phụ lục bridge</a></span></footer>
</main><script id="architecture-data" type="application/json">@@DATA@@</script><script>
'use strict';
const DATA=JSON.parse(document.getElementById('architecture-data').textContent), O=DATA.observed;
const escapeHtml=v=>String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const labels={observed:'SOURCE / CẤU HÌNH',unknown:'CHƯA XÁC MINH',absent:'CHƯA CÓ ADAPTER',concept:'LUỒNG KHÁI NIỆM'};
const baseNodes=Object.fromEntries(DATA.nodes.map(n=>[n.id,n]));
function fact(label,path){let value=O;for(const p of path.split('.'))value=value[p];return{label,value,source:'observed-architecture.json',path};}
function localNode(id,label,sub,summary,paths,note='',state='observed'){return{id,label,sub,summary,note,state,evidence:'bridge_static_audit.reference_lines',facts:paths.map(p=>fact(...p))};}
const loopNodes=DATA.loop_nodes, lifeNodes=DATA.lifecycle_nodes;
const modes=DATA.modes.map(m=>({...m,sub:m.slug,state:'observed',summary:m.kind==='custom'?'Custom mode tham chiếu; đối chiếu slug với snapshot mode đã lưu.':'Mode built-in thấy trong bản Roo đã cài.',note:'Nhóm công cụ không tự là sandbox toàn workflow; xét mode switch, subtasks và approval. Không suy mode là model/agent độc lập.',evidence:m.path,facts:[{label:'Định nghĩa mode',value:m.definition||O.builtin_modes.find(x=>x.slug===m.slug),source:m.source,path:m.path},DATA.mode_resolution_evidence,DATA.mode_switch_evidence,fact('Cho đổi mode','settings.alwaysAllowModeSwitch'),fact('Cho subtasks','settings.alwaysAllowSubtasks')]}));
const views={
overview:{title:'Nội bộ Roo trong VS Code',sub:'Từ extension/webview tới task engine, model, công cụ và dữ liệu lưu.',nodes:DATA.nodes,selected:'roo',edges:DATA.overview_edges,note:'Quan hệ đọc từ source/settings; không phải trace live. Các tích hợp bên ngoài nằm ở phụ lục riêng.'},
modes:{title:DATA.modes.length+' Roo modes · '+DATA.counts.builtin+' built-in + '+DATA.counts.custom+' custom',sub:'Chọn chế độ theo vai trò và nhóm công cụ; mode không phải model riêng.',nodes:modes,selected:'mode-'+O.settings.mode,edges:[],note:'Một Roo host với nhiều chế độ. Không có bằng chứng bảy agent hoặc bảy model chạy độc lập/song song.'},
loop:{title:'Model đề nghị; Roo thực thi',sub:'Task gọi provider, nhận phản hồi, kiểm công cụ rồi đưa kết quả trở lại vòng lặp.',nodes:loopNodes,selected:'tools',edges:DATA.loop_edges,note:'Sơ đồ vòng công cụ là mô tả kiến trúc. Lần rà không gửi request, không chạy task/tool mới.'},
lifecycle:{title:'Task cha và subtask trong Roo',sub:'new_task → task con → kết quả → mở lại task cha; không phải queue của bridge.',nodes:lifeNodes,selected:'reopen',edges:DATA.lifecycle_edges,note:'Luồng cha/con đọc từ source. Mode không phải tiến trình độc lập; chưa chứng minh bảy agent chạy song song.'}};
function nodeButton(n){return '<button class="node '+n.state+'" data-node="'+escapeHtml(n.id)+'" aria-pressed="false"><span class="state">'+labels[n.state]+'</span><strong>'+escapeHtml(n.label)+'</strong><small>'+escapeHtml(n.sub)+'</small></button>';}
function groupLabel(groups){return groups.length?groups.map(g=>typeof g==='string'?g:JSON.stringify(g)).join(' · '):'groups: []';}
function renderModes(){return '<div class="mode-groups">'+['builtin','custom'].map(kind=>'<div><p class="mode-group-title">'+(kind==='builtin'?DATA.counts.builtin+' BUILT-IN':DATA.counts.custom+' CUSTOM')+'</p><div class="mode-grid">'+modes.filter(m=>m.kind===kind).map(m=>'<button class="node" data-node="'+escapeHtml(m.id)+'" aria-pressed="false"><span class="state">'+(m.kind==='builtin'?'BUILT-IN':'CUSTOM')+'</span><strong>'+escapeHtml(m.label)+'</strong><small>'+escapeHtml(m.slug)+'</small><span class="group-pill">'+escapeHtml(groupLabel(m.groups))+'</span></button>').join('')+'</div></div>').join('')+'</div>';}
for(const [id,v]of Object.entries(views)){const section=document.createElement('section');section.id='view-'+id;section.className='view '+(id==='loop'?'loop':'');section.setAttribute('role','tabpanel');section.setAttribute('aria-labelledby','tab-'+id);section.hidden=id!=='overview';section.innerHTML='<div class="view-heading"><div><h2>'+v.title+'</h2><p class="sub">'+v.sub+'</p></div><div class="legend"><span>Source / cấu hình</span><span>Chưa xác minh / chưa có</span></div></div><div class="layout"><div class="board"><div class="board-label">'+(id==='modes'?'CHỌN MODE ĐỂ ĐỐI CHIẾU QUYỀN':'CHỌN MỘT KHỐI ĐỂ XEM BẰNG CHỨNG')+'</div>'+(id==='modes'?renderModes():'<div class="diagram" data-diagram="'+id+'"><svg class="wires" aria-hidden="true"></svg>'+v.nodes.map(nodeButton).join('')+'</div>')+'<p class="board-note">'+v.note+'</p></div><aside class="inspector" data-inspector="'+id+'" aria-live="polite"></aside></div>';document.getElementById('views').appendChild(section);}
function selectNode(view,id){const v=views[view],n=v.nodes.find(x=>x.id===id)||v.nodes[0];v.selected=n.id;const panel=document.getElementById('view-'+view);panel.querySelectorAll('[data-node]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.node===n.id)));panel.querySelector('[data-inspector]').innerHTML='<span class="state">'+labels[n.state]+'</span><h3>'+escapeHtml(n.label)+'</h3><p>'+escapeHtml(n.summary)+'</p>'+(n.note?'<p class="notice">'+escapeHtml(n.note)+'</p>':'')+'<dl class="facts">'+n.facts.map(f=>'<div class="fact-row"><dt>'+escapeHtml(f.label)+'</dt><dd>'+escapeHtml(typeof f.value==='string'?f.value:JSON.stringify(f.value,null,2))+'</dd><span class="source-path">'+escapeHtml(f.source+' → '+f.path)+'</span></div>').join('')+'</dl><p class="evidence">Bằng chứng: <code>'+escapeHtml(n.evidence)+'</code><br><a href="observed-architecture.json">Snapshot & fingerprint nguồn</a> · <a href="custom-modes.example.json">Mode tham chiếu</a></p>';}
function draw(view){const v=views[view],diagram=document.querySelector('[data-diagram="'+view+'"]');if(!diagram||diagram.closest('[hidden]'))return;const box=diagram.getBoundingClientRect(),svg=diagram.querySelector('svg');svg.setAttribute('viewBox','0 0 '+box.width+' '+box.height);let markup='<defs><marker id="arrow-'+view+'" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor" stroke="none"/></marker></defs>';for(const [i,edge]of v.edges.entries()){const a=diagram.querySelector('[data-node="'+edge[0]+'"]'),b=diagram.querySelector('[data-node="'+edge[1]+'"]');if(!a||!b)continue;const ra=a.getBoundingClientRect(),rb=b.getBoundingClientRect();let x1=ra.right-box.left,y1=(ra.top+ra.bottom)/2-box.top,x2=rb.left-box.left,y2=(rb.top+rb.bottom)/2-box.top,d;if(Math.abs(ra.top-rb.top)<3&&rb.left>ra.right&&rb.left-ra.right<60){d='M'+x1+','+y1+'L'+x2+','+y2;}else if(Math.abs(ra.top-rb.top)<3){x1=(ra.left+ra.right)/2-box.left;y1=ra.bottom-box.top;x2=(rb.left+rb.right)/2-box.left;y2=rb.bottom-box.top;const laneY=Math.max(y1,y2)+12+(i%3)*4;d='M'+x1+','+y1+'V'+laneY+'H'+x2+'V'+y2;}else if(Math.abs(ra.left-rb.left)<3&&rb.top>ra.bottom&&rb.top-ra.bottom<60){x1=(ra.left+ra.right)/2-box.left;y1=ra.bottom-box.top;x2=(rb.left+rb.right)/2-box.left;y2=rb.top-box.top;d='M'+x1+','+y1+'L'+x2+','+y2;}else if(rb.top>ra.bottom&&rb.top-ra.bottom<90){x1=(ra.left+ra.right)/2-box.left;y1=ra.bottom-box.top;x2=(rb.left+rb.right)/2-box.left;y2=rb.top-box.top;const laneY=(y1+y2)/2+(i%3-1)*4;d='M'+x1+','+y1+'V'+laneY+'H'+x2+'V'+y2;}else if(ra.top>rb.bottom&&ra.top-rb.bottom<90){x1=(ra.left+ra.right)/2-box.left;y1=ra.top-box.top;x2=(rb.left+rb.right)/2-box.left;y2=rb.bottom-box.top;const laneY=(y1+y2)/2+(i%3-1)*4;d='M'+x1+','+y1+'V'+laneY+'H'+x2+'V'+y2;}else{const lane=box.width-6-(i%3)*5;x2=rb.right-box.left;d='M'+x1+','+y1+'H'+lane+'V'+y2+'H'+x2;}markup+='<path class="'+(edge[2]==='dashed'?'dashed':'')+'" d="'+d+'" marker-end="url(#arrow-'+view+')"'+(edge[2]==='both'?' marker-start="url(#arrow-'+view+')"':'')+'/>';}svg.innerHTML=markup;}
let active='overview';function switchView(id){if(!views[id])return;active=id;document.querySelectorAll('nav [data-view]').forEach(b=>{const yes=b.dataset.view===id;b.setAttribute('aria-selected',String(yes));b.tabIndex=yes?0:-1;});document.querySelectorAll('.view').forEach(p=>p.hidden=p.id!=='view-'+id);selectNode(id,views[id].selected);requestAnimationFrame(()=>draw(id));}
document.addEventListener('click',event=>{const tab=event.target.closest('button[data-view]');if(tab){switchView(tab.dataset.view);return;}const node=event.target.closest('button[data-node]');if(node)selectNode(active,node.dataset.node);});
document.querySelector('nav').addEventListener('keydown',event=>{const tabs=[...document.querySelectorAll('nav [data-view]')],index=tabs.indexOf(document.activeElement);if(index<0)return;let next;if(event.key==='ArrowRight')next=(index+1)%tabs.length;if(event.key==='ArrowLeft')next=(index-1+tabs.length)%tabs.length;if(event.key==='Home')next=0;if(event.key==='End')next=tabs.length-1;if(next!==undefined){event.preventDefault();tabs[next].focus();switchView(tabs[next].dataset.view);}});
document.querySelector('h1').textContent='Roo trong VS Code · '+DATA.modes.length+' mode';document.getElementById('tab-modes').textContent=DATA.modes.length+' Modes';
document.getElementById('snapshot').textContent=O.checked_at.slice(0,10)+' · source/settings · không live';
for(const [id,v]of Object.entries(views))selectNode(id,v.selected);if(window.ResizeObserver)new ResizeObserver(()=>draw(active)).observe(document.getElementById('views'));else window.addEventListener('resize',()=>draw(active));switchView('overview');
</script></body></html>'''
