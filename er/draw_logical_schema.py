#!/usr/bin/env python3
"""Generate 8-table logical schema diagram for the GPU Reservation Management System."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.font_manager import FontProperties


FONT_PATH = "/System/Library/Fonts/STHeiti Medium.ttc"
PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_DIR / "报告"


def make_font(size: float, weight: str = "normal") -> FontProperties:
    return FontProperties(fname=FONT_PATH, size=size, weight=weight)


def draw_table_card(
    ax,
    x: float,
    y_top: float,
    w: float,
    title: str,
    subtitle: str,
    columns: list[tuple[str, str, str]],
    header_bg: str = "#1F4E79",
    border_c: str = "#1F4E79",
    badge_note: str | None = None,
) -> dict[str, tuple[float, float, float]]:
    row_h = 0.285
    head_h = 0.52
    note_h = 0.28 if badge_note else 0.0
    total_h = head_h + len(columns) * row_h + note_h + 0.08
    y_bot = y_top - total_h

    card = FancyBboxPatch(
        (x, y_bot),
        w,
        total_h,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor="#FFFFFF",
        edgecolor=border_c,
        linewidth=1.8,
        zorder=3,
    )
    ax.add_patch(card)

    hdr = FancyBboxPatch(
        (x, y_top - head_h),
        w,
        head_h,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor=header_bg,
        edgecolor=border_c,
        linewidth=1.6,
        zorder=4,
    )
    ax.add_patch(hdr)
    ax.text(
        x + 0.14,
        y_top - 0.18,
        title,
        ha="left",
        va="center",
        fontproperties=make_font(10.5, "bold"),
        color="#FFFFFF",
        zorder=5,
    )
    ax.text(
        x + w - 0.14,
        y_top - 0.18,
        subtitle,
        ha="right",
        va="center",
        fontproperties=make_font(8.8),
        color="#E2E8F0",
        zorder=5,
    )
    ax.text(
        x + 0.14,
        y_top - 0.39,
        "键 / 约束",
        ha="left",
        va="center",
        fontproperties=make_font(7.5),
        color="#CBD5E1",
        zorder=5,
    )
    ax.text(
        x + 1.00,
        y_top - 0.39,
        "列名",
        ha="left",
        va="center",
        fontproperties=make_font(7.5),
        color="#CBD5E1",
        zorder=5,
    )
    ax.text(
        x + w - 0.14,
        y_top - 0.39,
        "类型与约束摘要",
        ha="right",
        va="center",
        fontproperties=make_font(7.5),
        color="#CBD5E1",
        zorder=5,
    )

    col_anchors = {}
    for idx, (tag, col_name, col_type) in enumerate(columns):
        cy = y_top - head_h - (idx + 0.5) * row_h - 0.03
        if idx % 2 == 1:
            ax.add_patch(
                FancyBboxPatch(
                    (x + 0.03, cy - row_h / 2),
                    w - 0.06,
                    row_h,
                    boxstyle="square,pad=0",
                    facecolor="#F8FAFC",
                    edgecolor="none",
                    zorder=3,
                )
            )
        tag_color = "#64748B"
        if "PK" in tag:
            tag_color = "#B45309"
        elif "FK" in tag:
            tag_color = "#1D4ED8"
        elif "UK" in tag:
            tag_color = "#0F766E"

        ax.text(
            x + 0.12,
            cy,
            tag if tag else "·",
            ha="left",
            va="center",
            fontproperties=make_font(7.3, "bold" if tag else "normal"),
            color=tag_color,
            zorder=5,
        )
        ax.text(
            x + 1.00,
            cy,
            col_name,
            ha="left",
            va="center",
            fontproperties=make_font(8.2, "bold" if "PK" in tag else "normal"),
            color="#0F172A",
            zorder=5,
        )
        ax.text(
            x + w - 0.12,
            cy,
            col_type,
            ha="right",
            va="center",
            fontproperties=make_font(7.5),
            color="#475569",
            zorder=5,
        )
        col_anchors[col_name] = (x, x + w, cy)

    if badge_note:
        ny = y_bot + 0.16
        ax.text(
            x + 0.12,
            ny,
            badge_note,
            ha="left",
            va="center",
            fontproperties=make_font(7.4, "bold"),
            color="#6D28D9",
            zorder=5,
        )

    return col_anchors


def draw_fk_arrow(
    ax,
    pts: list[tuple[float, float]],
    label: str = "",
    label_pos: tuple[float, float] | None = None,
    color: str = "#1D4ED8",
    ls: str = "-",
):
    if len(pts) > 2:
        xs = [p[0] for p in pts[:-1]]
        ys = [p[1] for p in pts[:-1]]
        ax.plot(xs, ys, color=color, linewidth=1.55, linestyle=ls, zorder=2)
    arr = FancyArrowPatch(
        pts[-2],
        pts[-1],
        arrowstyle="-|>,head_length=6.8,head_width=3.8",
        color=color,
        linewidth=1.55,
        linestyle=ls,
        zorder=2,
    )
    ax.add_patch(arr)
    if label and label_pos:
        ax.text(
            label_pos[0],
            label_pos[1],
            label,
            ha="center",
            va="center",
            fontproperties=make_font(7.4, "bold"),
            color=color,
            bbox=dict(
                boxstyle="round,pad=0.14",
                facecolor="#FFFFFF",
                edgecolor=color,
                linewidth=0.7,
                alpha=0.96,
            ),
            zorder=6,
        )


def build_logical_schema():
    fig, ax = plt.subplots(figsize=(21.6, 13.0), dpi=300)
    ax.set_xlim(-0.2, 21.8)
    ax.set_ylim(0.1, 13.0)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    ax.text(
        10.8,
        12.60,
        "实验室 GPU 算力预约与使用管理数据库 —— 逻辑关系模式与主外键图（8 张表）",
        ha="center",
        va="center",
        fontproperties=make_font(16, "bold"),
        color="#0F172A",
    )
    ax.text(
        10.8,
        12.22,
        "箭头方向：外键表 → 被参照父表（全库 8 个外键均采用默认 NO ACTION / RESTRICT，禁止误删已有预约或设备台账）   |   紫 / 青虚线：双复合外键实现同机硬件一致性约束",
        ha="center",
        va="center",
        fontproperties=make_font(9.1),
        color="#475569",
    )

    # Column 1 (left, x=1.05, w=4.95): lab_group, lab_user, gpu_server, gpu_model
    c_grp = draw_table_card(
        ax,
        1.05,
        11.80,
        4.95,
        "lab_group",
        "课题组",
        [
            ("PK", "group_id", "INT AI"),
            ("UK", "group_name", "VARCHAR(50) NN"),
            ("", "weekly_quota_hours", "INT NN (CK >=0)"),
        ],
        badge_note="约束：uq_lab_group_name, ck_lab_group_quota",
    )

    c_usr = draw_table_card(
        ax,
        1.05,
        9.45,
        4.95,
        "lab_user",
        "实验室用户",
        [
            ("PK", "user_id", "INT AI"),
            ("", "user_name", "VARCHAR(50) NN"),
            ("", "role", "VARCHAR(10) NN (CK 3值)"),
            ("", "contact", "VARCHAR(50) NULL"),
            ("FK", "group_id", "INT NN"),
        ],
        badge_note="外键：fk_lab_user_group -> lab_group",
    )

    c_srv = draw_table_card(
        ax,
        1.05,
        6.20,
        4.95,
        "gpu_server",
        "GPU 服务器",
        [
            ("PK", "server_id", "INT AI"),
            ("UK", "hostname", "VARCHAR(50) NN"),
            ("", "location", "VARCHAR(100) NULL"),
        ],
        badge_note="约束：uq_gpu_server_hostname",
    )

    c_mod = draw_table_card(
        ax,
        1.05,
        3.45,
        4.95,
        "gpu_model",
        "GPU 型号（3NF 拆分表）",
        [
            ("PK", "model_id", "INT AI"),
            ("UK", "model_name", "VARCHAR(50) NN"),
            ("", "memory_gb", "INT NN (CK >0)"),
        ],
        header_bg="#475569",
        border_c="#475569",
        badge_note="3NF 独立拆表，消除 model_name -> memory_gb 传递依赖",
    )

    # Column 2 (middle, x=7.95, w=5.55): usage_log, reservation, gpu
    c_log = draw_table_card(
        ax,
        7.95,
        11.80,
        5.55,
        "usage_log",
        "上机使用记录（1:1 弱实体）",
        [
            ("PK/FK", "reservation_id", "INT NN"),
            ("", "actual_start", "DATETIME NN"),
            ("", "actual_end", "DATETIME NULL (CK >=start)"),
            ("", "avg_util", "DECIMAL(5,2) NULL (0~100)"),
        ],
        header_bg="#1E3A5F",
        border_c="#1E3A5F",
        badge_note="主键即外键 fk_usage_reservation -> reservation",
    )

    c_res = draw_table_card(
        ax,
        7.95,
        9.45,
        5.55,
        "reservation",
        "算力预约单",
        [
            ("PK/UK", "reservation_id", "INT AI (与 server_id 复合唯一)"),
            ("FK", "user_id", "INT NN"),
            ("FK/UK", "server_id", "INT NN"),
            ("", "start_time", "DATETIME NN (整点/IDX)"),
            ("", "end_time", "DATETIME NN (>start, <=48h)"),
            ("", "status", "VARCHAR(10) DEFAULT '待使用'"),
            ("", "created_at", "DATETIME DEFAULT"),
        ],
        badge_note="核心索引：idx_reservation_start, idx_reservation_user_start",
    )

    c_gpu = draw_table_card(
        ax,
        7.95,
        5.35,
        5.55,
        "gpu",
        "GPU 加速卡",
        [
            ("PK/UK", "gpu_id", "INT AI (与 server_id 复合唯一)"),
            ("FK/UK", "server_id", "INT NN"),
            ("UK", "gpu_index", "INT NN (同机槽位唯一)"),
            ("FK", "model_id", "INT NN"),
            ("", "status", "VARCHAR(10) DEFAULT '可用' (CK 2值)"),
        ],
        badge_note="uq_gpu_server_index(server_id, gpu_index); uq_gpu_id_server",
    )

    # Column 3 (right, x=15.55, w=5.65): reservation_gpu + Design notes card
    c_rg = draw_table_card(
        ax,
        15.55,
        8.95,
        5.65,
        "reservation_gpu",
        "预约占用卡明细（M:N + 同机约束）",
        [
            ("PK/FK", "reservation_id", "INT NN"),
            ("PK/FK", "gpu_id", "INT NN"),
            ("FK", "server_id", "INT NN (2NF 受控冗余)"),
        ],
        header_bg="#0F766E",
        border_c="#0F766E",
        badge_note="双复合外键同框锁定 server_id，杜绝跨机拼卡预约",
    )

    # Design Explanation Box in bottom-right
    note_box = FancyBboxPatch(
        (15.55, 1.65),
        5.65,
        3.85,
        boxstyle="round,pad=0.08,rounding_size=0.08",
        facecolor="#F8FAFC",
        edgecolor="#94A3B8",
        linewidth=1.3,
        zorder=3,
    )
    ax.add_patch(note_box)
    ax.text(
        15.75,
        5.18,
        "规范化与完整性设计关键说明",
        ha="left",
        va="center",
        fontproperties=make_font(10.2, "bold"),
        color="#0F2942",
        zorder=4,
    )
    notes = [
        "1. 1NF 与原子性：8 张表均仅存单一值；",
        "   一次多卡占用独立拆为关联表 reservation_gpu。",
        "2. 2NF 受控例外（核心工程权衡）：",
        "   reservation_gpu.server_id 可由 reservation_id 或",
        "   gpu_id 单独决定，理论属部分函数依赖；保留它",
        "   并通过 fk_rg_reservation(reservation_id, server_id)",
        "   与 fk_rg_gpu(gpu_id, server_id) 双复合外键交叉校验，",
        "   使 MySQL 声明式阻止跨服务器混卡预约（见测试 T2）。",
        "3. 3NF 彻底消解：GPU 型号显存独立为 gpu_model 表，",
        "   消除 gpu 表的传递依赖（gpu_id -> model -> memory_gb）。",
        "4. 并发唯一防线：同卡同时间段重叠依赖存储过程",
        "   sp_create_reservation + SELECT ... FOR UPDATE 串行加锁。",
    ]
    for i, line in enumerate(notes):
        ax.text(
            15.75,
            4.78 - i * 0.255,
            line,
            ha="left",
            va="center",
            fontproperties=make_font(8.1),
            color="#334155",
            zorder=4,
        )

    # --- Arrows ---
    # 1. lab_user.group_id -> lab_group.group_id (left outer rail x=0.48)
    draw_fk_arrow(
        ax,
        [(1.05, c_usr["group_id"][2]), (0.48, c_usr["group_id"][2]), (0.48, c_grp["group_id"][2]), (1.05, c_grp["group_id"][2])],
        label="fk_lab_user_group",
        label_pos=(0.48, 9.85),
    )

    # 2. reservation.user_id -> lab_user.user_id (mid-left rail x=6.98)
    draw_fk_arrow(
        ax,
        [(7.95, c_res["user_id"][2]), (6.98, c_res["user_id"][2]), (6.98, c_usr["user_id"][2]), (6.00, c_usr["user_id"][2])],
        label="fk_reservation_user",
        label_pos=(6.98, 9.05),
    )

    # 3. reservation.server_id -> gpu_server.server_id (mid-left rail x=7.22)
    draw_fk_arrow(
        ax,
        [(7.95, c_res["server_id"][2]), (7.22, c_res["server_id"][2]), (7.22, c_srv["server_id"][2] + 0.06), (6.00, c_srv["server_id"][2] + 0.06)],
        label="fk_reservation_server",
        label_pos=(7.05, 6.75),
    )

    # 4. gpu.server_id -> gpu_server.server_id (mid-left inner rail x=6.62)
    draw_fk_arrow(
        ax,
        [(7.95, c_gpu["server_id"][2]), (6.62, c_gpu["server_id"][2]), (6.62, c_srv["server_id"][2] - 0.06), (6.00, c_srv["server_id"][2] - 0.06)],
        label="fk_gpu_server",
        label_pos=(6.68, 4.92),
    )

    # 5. gpu.model_id -> gpu_model.model_id (mid-left rail x=6.98)
    draw_fk_arrow(
        ax,
        [(7.95, c_gpu["model_id"][2]), (6.98, c_gpu["model_id"][2]), (6.98, c_mod["model_id"][2]), (6.00, c_mod["model_id"][2])],
        label="fk_gpu_model",
        label_pos=(6.98, 3.28),
    )

    # 6. usage_log.reservation_id -> reservation.reservation_id (right side of col 2, x=14.08)
    draw_fk_arrow(
        ax,
        [(13.50, c_log["reservation_id"][2]), (14.08, c_log["reservation_id"][2]), (14.08, c_res["reservation_id"][2] + 0.07), (13.50, c_res["reservation_id"][2] + 0.07)],
        label="fk_usage_reservation (1:1)",
        label_pos=(14.08, 10.05),
        color="#1E3A5F",
    )

    # 7. Composite FK: reservation_gpu.(reservation_id, server_id) -> reservation.(reservation_id, server_id)
    draw_fk_arrow(
        ax,
        [(15.55, c_rg["reservation_id"][2]), (14.52, c_rg["reservation_id"][2]), (14.52, c_res["reservation_id"][2] - 0.07), (13.50, c_res["reservation_id"][2] - 0.07)],
        color="#7C3AED",
        ls="--",
    )
    draw_fk_arrow(
        ax,
        [(15.55, c_rg["server_id"][2] + 0.04), (14.52, c_rg["server_id"][2] + 0.04), (14.52, c_res["server_id"][2]), (13.50, c_res["server_id"][2])],
        label="fk_rg_reservation\n(reservation_id, server_id)",
        label_pos=(14.52, 8.62),
        color="#7C3AED",
        ls="--",
    )

    # 8. Composite FK: reservation_gpu.(gpu_id, server_id) -> gpu.(gpu_id, server_id)
    draw_fk_arrow(
        ax,
        [(15.55, c_rg["gpu_id"][2]), (14.95, c_rg["gpu_id"][2]), (14.95, c_gpu["gpu_id"][2]), (13.50, c_gpu["gpu_id"][2])],
        color="#0F766E",
        ls="--",
    )
    draw_fk_arrow(
        ax,
        [(15.55, c_rg["server_id"][2] - 0.05), (14.72, c_rg["server_id"][2] - 0.05), (14.72, c_gpu["server_id"][2]), (13.50, c_gpu["server_id"][2])],
        label="fk_rg_gpu\n(gpu_id, server_id)",
        label_pos=(14.84, 5.75),
        color="#0F766E",
        ls="--",
    )

    # Legend bar at bottom
    ax.add_patch(
        FancyBboxPatch(
            (1.05, 0.35),
            20.15,
            0.78,
            boxstyle="round,pad=0.05,rounding_size=0.06",
            facecolor="#F1F5F9",
            edgecolor="#CBD5E1",
            linewidth=1.1,
            zorder=3,
        )
    )
    ax.text(
        1.35,
        0.74,
        "图例说明：  [PK] 主键    [FK] 外键    [UK] 唯一键    [AI] AUTO_INCREMENT    [CK] CHECK 约束    [NN] NOT NULL",
        ha="left",
        va="center",
        fontproperties=make_font(8.8, "bold"),
        color="#1E293B",
        zorder=4,
    )
    ax.text(
        20.90,
        0.74,
        "全库共 8 张基表 · 3 个视图 · 4 个存储过程 · 10 条 CHECK 约束 · 8 个外键（NO ACTION）",
        ha="right",
        va="center",
        fontproperties=make_font(8.6),
        color="#475569",
        zorder=4,
    )

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    png_path = REPORT_DIR / "GPU算力预约管理-逻辑关系模式图.png"
    svg_path = REPORT_DIR / "GPU算力预约管理-逻辑关系模式图.svg"
    fig.savefig(png_path, dpi=300, bbox_inches="tight", pad_inches=0.18)
    fig.savefig(svg_path, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    print(f"Saved: {png_path}\nSaved: {svg_path}")


if __name__ == "__main__":
    build_logical_schema()
