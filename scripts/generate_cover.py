#!/usr/bin/env python3
"""EPUB 표지 이미지(cover.png)를 생성하는 스크립트."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


WIDTH = 1200
HEIGHT = 1800
TTC_PATH = "/System/Library/Fonts/AppleSDGothicNeo.ttc"
FALLBACK_KO_FONT = "/System/Library/Fonts/Supplemental/AppleGothic.ttf"
MONO_CANDIDATES = [
    "/System/Library/Fonts/SFNSMono.ttf",
    "/System/Library/Fonts/Menlo.ttc",
    "/System/Library/Fonts/Monaco.ttf",
]


def find_korean_font_indices(ttc_path: str) -> tuple[int, int]:
    """AppleSDGothicNeo.ttc에서 Regular와 Bold/ExtraBold 인덱스를 찾는다."""
    regular_idx = 0
    bold_idx = 0
    for idx in range(20):
        try:
            font = ImageFont.truetype(ttc_path, size=40, index=idx)
            family, style = font.getname()
            style_lower = style.lower()
            if "regular" in style_lower:
                regular_idx = idx
            elif "extrabold" in style_lower or style_lower == "bold":
                bold_idx = idx
        except OSError:
            break
    return regular_idx, bold_idx


def load_ko_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    """안전하게 한글 폰트를 로드한다."""
    if Path(TTC_PATH).exists():
        reg_idx, bold_idx = find_korean_font_indices(TTC_PATH)
        idx = bold_idx if bold else reg_idx
        return ImageFont.truetype(TTC_PATH, size=size, index=idx)
    return ImageFont.truetype(FALLBACK_KO_FONT, size=size)


def load_mono_font(size: int) -> ImageFont.FreeTypeFont:
    """모노스페이스 폰트를 로드한다."""
    for path in MONO_CANDIDATES:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size, index=0)
            except OSError:
                continue
    return load_ko_font(size=size, bold=False)


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    y: int,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int],
    max_width: int = 1040,
) -> int:
    """좌우 중앙 정렬로 텍스트를 그리고 아래쪽 y 좌표를 반환한다."""
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    if text_w > max_width:
        raise ValueError(f"텍스트 폭({text_w})이 최대 허용 폭({max_width})을 초과함: {text}")
    x = (WIDTH - text_w) // 2 - bbox[0]
    draw.text((x, y - bbox[1]), text, font=font, fill=fill)
    return y + text_h


def generate_cover(output_path: Path) -> None:
    """1200x1800 해상도의 EPUB 표지 이미지를 생성한다."""
    img = Image.new("RGB", (WIDTH, HEIGHT), (11, 16, 27))
    draw = ImageDraw.Draw(img)

    # 배경 그라데이션 느낌의 수평 밴드
    for y in range(0, HEIGHT, 4):
        ratio = y / HEIGHT
        r = int(10 + 8 * ratio)
        g = int(15 + 12 * ratio)
        b = int(28 + 18 * (1 - abs(ratio - 0.5) * 2))
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b), width=4)

    # 미세한 네트워크 그리드
    grid_color = (22, 33, 54)
    for x in range(80, WIDTH, 80):
        draw.line([(x, 80), (x, HEIGHT - 80)], fill=grid_color, width=1)
    for y in range(80, HEIGHT, 80):
        draw.line([(80, y), (WIDTH - 80, y)], fill=grid_color, width=1)

    # 외곽 프레임
    draw.rectangle([(64, 64), (WIDTH - 64, HEIGHT - 64)], outline=(44, 72, 118), width=2)
    draw.rectangle([(76, 76), (WIDTH - 76, HEIGHT - 76)], outline=(27, 45, 77), width=1)

    # 네트워크 노드 및 패킷 경로 장식 (상단~중단 배경)
    nodes = [
        (220, 420),
        (460, 340),
        (740, 390),
        (960, 310),
        (340, 580),
        (600, 500),
        (860, 560),
    ]
    edges = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 2), (5, 6), (2, 6), (1, 5)]
    for i, j in edges:
        draw.line([nodes[i], nodes[j]], fill=(38, 76, 128), width=2)
    for idx, (nx, ny) in enumerate(nodes):
        color = (72, 187, 120) if idx == 5 else (56, 139, 253)
        r = 9 if idx == 5 else 6
        draw.ellipse([(nx - r, ny - r), (nx + r, ny + r)], fill=color)

    # 상단 모노스페이스 헤더
    mono_sm = load_mono_font(24)
    mono_md = load_mono_font(28)
    mono_badge = load_mono_font(76)
    ko_title = load_ko_font(96, bold=True)
    ko_sub = load_ko_font(38, bold=False)
    ko_author = load_ko_font(30, bold=False)

    draw_centered_text(
        draw, 130, "INCIDENT REPORT // 2026-10-17 03:00 KST", mono_sm, (112, 148, 204)
    )

    # 중앙 강조 배지 ($0.75)
    badge_w, badge_h = 440, 150
    bx0 = (WIDTH - badge_w) // 2
    by0 = 670
    draw.rounded_rectangle(
        [(bx0, by0), (bx0 + badge_w, by0 + badge_h)],
        radius=16,
        fill=(16, 28, 48),
        outline=(72, 187, 120),
        width=3,
    )
    draw_centered_text(draw, by0 + 34, "$0.75", mono_badge, (104, 211, 145))

    # 구분선
    draw.line([(260, 885), (WIDTH - 260, 885)], fill=(56, 139, 253), width=2)

    # 한글 제목 (2줄 구성으로 힘있고 안정적인 배치)
    y_next = draw_centered_text(draw, 955, "0.75달러의", ko_title, (240, 246, 252))
    y_next = draw_centered_text(draw, y_next + 28, "뻐꾸기", ko_title, (240, 246, 252))

    # 부제
    y_next = draw_centered_text(
        draw, y_next + 65, "2026년, 어느 평범한 개발자의 추적기", ko_sub, (165, 190, 224)
    )

    # 하단 경로 메타 텍스트
    draw.line([(180, 1450), (WIDTH - 180, 1450)], fill=(38, 60, 96), width=1)
    draw_centered_text(
        draw, 1495, "PQC // ML-KEM-768 // eBPF // DoH", mono_sm, (104, 211, 145)
    )
    draw_centered_text(
        draw, 1545, "PANGYO -> SHENYANG -> NORTHERN VIRGINIA", mono_md, (132, 162, 206)
    )
    draw_centered_text(draw, 1635, "단편 사이버 첩보 소설 | Antigravity", ko_author, (148, 163, 184))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path, format="PNG")
    print(f"표지 생성 완료: {output_path}")


if __name__ == "__main__":
    generate_cover(Path(__file__).resolve().parent.parent / "assets" / "cover.png")
