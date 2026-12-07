#!/usr/bin/env python3
"""Velog/포스타입용 16:9 가로형 썸네일(1600x900)을 생성하는 스크립트."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1600
HEIGHT = 900
TTC_PATH = "/System/Library/Fonts/AppleSDGothicNeo.ttc"
FALLBACK_KO_FONT = "/System/Library/Fonts/Supplemental/AppleGothic.ttf"
MONO_CANDIDATES = [
    "/System/Library/Fonts/SFNSMono.ttf",
    "/System/Library/Fonts/Menlo.ttc",
    "/System/Library/Fonts/Monaco.ttf",
]


def find_korean_font_indices(ttc_path: str) -> tuple[int, int]:
    regular_idx = 0
    bold_idx = 0
    for idx in range(20):
        try:
            font = ImageFont.truetype(ttc_path, size=40, index=idx)
            _, style = font.getname()
            s = style.lower()
            if "regular" in s:
                regular_idx = idx
            elif "extrabold" in s or s == "bold":
                bold_idx = idx
        except OSError:
            break
    return regular_idx, bold_idx


def load_ko_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    if Path(TTC_PATH).exists():
        reg_idx, bold_idx = find_korean_font_indices(TTC_PATH)
        return ImageFont.truetype(TTC_PATH, size=size, index=bold_idx if bold else reg_idx)
    return ImageFont.truetype(FALLBACK_KO_FONT, size=size)


def load_mono_font(size: int) -> ImageFont.FreeTypeFont:
    for path in MONO_CANDIDATES:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size, index=0)
            except OSError:
                continue
    return load_ko_font(size=size, bold=False)


def render_thumb(
    out_path: Path,
    badge_text: str,
    eyebrow: str,
    main_title: str,
    sub_title: str,
    footer_tag: str,
    accent: tuple[int, int, int] = (72, 187, 120),
) -> None:
    img = Image.new("RGB", (WIDTH, HEIGHT), (11, 16, 27))
    draw = ImageDraw.Draw(img)

    # 배경 그라데이션
    for y in range(0, HEIGHT, 4):
        ratio = y / HEIGHT
        r = int(10 + 9 * ratio)
        g = int(15 + 11 * ratio)
        b = int(28 + 18 * (1 - abs(ratio - 0.5) * 2))
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b), width=4)

    # 그리드
    grid = (21, 32, 52)
    for x in range(60, WIDTH, 60):
        draw.line([(x, 48), (x, HEIGHT - 48)], fill=grid, width=1)
    for y in range(60, HEIGHT, 60):
        draw.line([(48, y), (WIDTH - 48, y)], fill=grid, width=1)

    # 외곽 프레임
    draw.rectangle([(44, 44), (WIDTH - 44, HEIGHT - 44)], outline=(44, 72, 118), width=2)
    draw.rectangle([(54, 54), (WIDTH - 54, HEIGHT - 54)], outline=(27, 45, 77), width=1)

    # 우측 네트워크 토폴로지 장식
    nodes = [
        (1060, 210),
        (1240, 150),
        (1430, 240),
        (1140, 410),
        (1340, 360),
        (1470, 510),
        (1190, 610),
        (1380, 660),
    ]
    edges = [
        (0, 1), (1, 2), (0, 3), (1, 4), (2, 4),
        (2, 5), (3, 4), (4, 5), (3, 6), (4, 6), (4, 7), (5, 7), (6, 7),
    ]
    for i, j in edges:
        draw.line([nodes[i], nodes[j]], fill=(34, 68, 114), width=2)
    for idx, (nx, ny) in enumerate(nodes):
        color = accent if idx == 4 else (56, 139, 253)
        rad = 11 if idx == 4 else 7
        draw.ellipse([(nx - rad, ny - rad), (nx + rad, ny + rad)], fill=color)

    # 좌측 콘텐츠 정렬
    left_x = 110
    mono_sm = load_mono_font(24)
    mono_badge = load_mono_font(34)
    ko_eyebrow = load_ko_font(30, bold=False)
    ko_title = load_ko_font(84, bold=True)
    ko_sub = load_ko_font(36, bold=False)

    # 상단 메타 로그
    draw.text((left_x, 102), footer_tag, font=mono_sm, fill=(112, 148, 204))

    # 배지 박스
    bbox = draw.textbbox((0, 0), badge_text, font=mono_badge)
    bw = (bbox[2] - bbox[0]) + 52
    bh = 68
    by0 = 178
    draw.rounded_rectangle(
        [(left_x, by0), (left_x + bw, by0 + bh)],
        radius=12,
        fill=(16, 28, 48),
        outline=accent,
        width=3,
    )
    tx = left_x + 26 - bbox[0]
    ty = by0 + (bh - (bbox[3] - bbox[1])) // 2 - bbox[1]
    draw.text((tx, ty), badge_text, font=mono_badge, fill=accent)

    # 시리즈/장 라벨
    draw.text((left_x, 290), eyebrow, font=ko_eyebrow, fill=(165, 190, 224))

    # 메인 제목 (최대 폭 체크)
    title_font = ko_title
    tb = draw.textbbox((0, 0), main_title, font=title_font)
    if (tb[2] - tb[0]) > 920:
        title_font = load_ko_font(68, bold=True)
    draw.text((left_x, 355), main_title, font=title_font, fill=(242, 247, 253))

    # 구분선
    draw.line([(left_x, 495), (left_x + 420, 495)], fill=(56, 139, 253), width=3)

    # 부제
    sub_font = ko_sub
    sb = draw.textbbox((0, 0), sub_title, font=sub_font)
    if (sb[2] - sb[0]) > 960:
        sub_font = load_ko_font(30, bold=False)
    draw.text((left_x, 535), sub_title, font=sub_font, fill=(195, 212, 236))

    # 하단 시그니처 바
    draw.line([(left_x, 735), (WIDTH - 110, 735)], fill=(38, 60, 96), width=1)
    draw.text(
        (left_x, 768),
        "0.75달러의 뻐꾸기  |  2026 현대 해킹 단편 소설 (전 6화)",
        font=load_ko_font(26, bold=False),
        fill=(148, 163, 184),
    )
    right_tag = "PANGYO -> SHENYANG -> VIRGINIA"
    rb = draw.textbbox((0, 0), right_tag, font=mono_sm)
    draw.text(
        (WIDTH - 110 - (rb[2] - rb[0]), 772),
        right_tag,
        font=mono_sm,
        fill=accent,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")


def main() -> None:
    out_dir = Path(__file__).resolve().parent.parent / "assets" / "thumbnails"
    specs = [
        (
            "thumb_series.png",
            "$0.75 // SERIES",
            "2026 현대 해킹 단편 소설 (전 6화)",
            "0.75달러의 뻐꾸기",
            "망 분리된 판교 서버의 1,040원 오차에서 시작된 추적기",
            "INCIDENT REPORT // PQC // ML-KEM-768 // eBPF",
            (72, 187, 120),
        ),
        (
            "thumb_ep01.png",
            "EP. 01 / 06",
            "0.75달러의 뻐꾸기 · 제1화 (판교)",
            "1,040원의 오차",
            "외부망을 끊어둔 VPC에서 매월 17일 새벽 3시에 찍힌 0.75달러",
            "AWS FINOPS // TETRAGON eBPF // DoH BEACON",
            (72, 187, 120),
        ),
        (
            "thumb_ep02.png",
            "EP. 02 / 06",
            "0.75달러의 뻐꾸기 · 제2화 (서울 을지로)",
            "둥지 속의 알",
            "주사위에 박힌 0.1g의 납, 그리고 숨 쉬는 리듬이 없는 14분 커밋",
            "GHIDRA // ML-KEM-768 DRBG // ASN 4837",
            (56, 189, 248),
        ),
        (
            "thumb_ep03.png",
            "EP. 03 / 06",
            "0.75달러의 뻐꾸기 · 제3화 (중국 선양)",
            "선양의 그림자",
            "0.2초 풀린 딥페이크, 그리고 TTL 56 뒤에 숨은 4차 수집 라인",
            "DEEPFAKE // OPTICAL TAP // 4TH-PARTY COLLECTION",
            (251, 191, 36),
        ),
        (
            "thumb_ep04.png",
            "EP. 04 / 06",
            "0.75달러의 뻐꾸기 · 제4화 (미국 버지니아)",
            "노던 버지니아의 블랙박스",
            "카나리 로그 0.012초 뒤, 네 강대국을 문받침 삼은 뻐꾸기의 정체",
            "LAPTOP FARM // NOBUS // KESTREL-7",
            (248, 113, 113),
        ),
        (
            "thumb_ep05.png",
            "EP. 05 / 06",
            "0.75달러의 뻐꾸기 · 제5화 (서울)",
            "재현 가능한 진실",
            "역사상 가장 지루한 PR 제목으로 강대국 네 개의 뒤통수를 치다",
            "REPRODUCIBLE BUILDS // SLSA L3 // OSS-SECURITY",
            (167, 139, 250),
        ),
        (
            "thumb_ep06.png",
            "EP. 06 / FINAL",
            "0.75달러의 뻐꾸기 · 최종화 (판교)",
            "에필로그: 0.03달러",
            "완결 + 기술 고증 노트 & 무료 EPUB 전자책 다운로드",
            "SA-EAST-1 // $0.03 // TSHARK -I ETH0",
            (72, 187, 120),
        ),
    ]
    for fname, badge, eyebrow, title, sub, tag, accent in specs:
        render_thumb(out_dir / fname, badge, eyebrow, title, sub, tag, accent)
        print("생성:", out_dir / fname)


if __name__ == "__main__":
    main()
