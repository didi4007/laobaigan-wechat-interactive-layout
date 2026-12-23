#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero-dependency renderer for 印象衡水老白干 WeChat Official Account interactive layouts.
Reads an article JSON config and emits:
  - <out-dir>/wechat_body_pure.html  (100% WeChat MP whitelist compliant body)
  - <out-dir>/wechat_preview.html    (Interactive local preview & one-click copy shell)
"""

import argparse
import html
import json
import shutil
from pathlib import Path
from typing import Any, Dict, List

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_TOP_GIF = SKILL_DIR / 'assets' / 'top_banner.gif'

SORGHUM_PATHS = (
    '<path fill="#b58441" d="M405 45C511 45 498 15 602 27C510 20 502 48 405 46.6Z"></path>'
    '<path fill="#cda466" d="M468 44C518 33 528 8 583 5C540 5 532 34 468 44ZM503 37Q526 27 592 53Q562 30 503 37Z"></path>'
    '<path fill="none" stroke="#ae7930" stroke-width="1.3" d="M487 41Q520 29 555 9M478 43Q538 28 577 48M553 26Q585 14 608 13M560 26Q593 27 614 48M525 33Q558 14 592 10"></path>'
    '<path fill="#b88540" d="M578 17a4 3 0 1 0 8 1a4 3 0 1 0-8-1M589 11a4 3 0 1 0 8 1a4 3 0 1 0-8-1M600 9a4 3 0 1 0 8 1a4 3 0 1 0-8-1M610 16a4 3 0 1 0 8 1a4 3 0 1 0-8-1M620 12a4 3 0 1 0 8 1a4 3 0 1 0-8-1M605 25a4 3 0 1 0 8 1a4 3 0 1 0-8-1M622 23a4 3 0 1 0 8 1a4 3 0 1 0-8-1M633 18a4 3 0 1 0 8 1a4 3 0 1 0-8-1M640 27a4 3 0 1 0 8 1a4 3 0 1 0-8-1M651 26a4 3 0 1 0 8 1a4 3 0 1 0-8-1M660 34a4 3 0 1 0 8 1a4 3 0 1 0-8-1M636 36a4 3 0 1 0 8 1a4 3 0 1 0-8-1M610 39a4 3 0 1 0 8 1a4 3 0 1 0-8-1M620 41a4 3 0 1 0 8 1a4 3 0 1 0-8-1M594 33a4 3 0 1 0 8 1a4 3 0 1 0-8-1M645 44a4 3 0 1 0 8 1a4 3 0 1 0-8-1M674 39a4 3 0 1 0 8 1a4 3 0 1 0-8-1"></path>'
    '<path fill="#ac3220" d="M584 23a5 4 0 1 0 10 1a5 4 0 1 0-10-1M610 29a5 4 0 1 0 10 1a5 4 0 1 0-10-1M628 29a5 4 0 1 0 10 1a5 4 0 1 0-10-1M650 37a5 4 0 1 0 10 1a5 4 0 1 0-10-1"></path>'
)


def esc(text: Any) -> str:
    return html.escape(str(text or ''), quote=True)


def border_beam_line(reverse: bool = False) -> str:
    dash_vals = '-390;90' if reverse else '90;-390'
    gold_vals = '-330;150' if reverse else '150;-330'
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 8" style="display:block;width:100%;height:auto;overflow:hidden;">'
        '<rect x="0" y="3" width="480" height="2" fill="#e8d5b0"></rect>'
        '<path d="M0 4H480" stroke="#a3231c" stroke-width="2.6" stroke-dasharray="90 390" stroke-linecap="round">'
        f'<animate attributeName="stroke-dashoffset" values="{dash_vals}" dur="3.8s" repeatCount="indefinite"></animate>'
        '</path>'
        '<path d="M0 4H480" stroke="#cda466" stroke-width="2" stroke-dasharray="44 436" stroke-linecap="round" opacity="0.9">'
        f'<animate attributeName="stroke-dashoffset" values="{gold_vals}" dur="3.8s" repeatCount="indefinite"></animate>'
        '</path>'
        '</svg>'
    )


def chapter_header_svg(num: str, title: str, eyebrow: str) -> str:
    return (
        '<section style="margin:28px 5% 12px;">'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 56" style="display:block;width:100%;height:auto;overflow:hidden;">'
        '<rect x="0" y="6" width="38" height="32" rx="6" fill="#a3231c"></rect>'
        f'<text x="19" y="28" text-anchor="middle" font-family="Georgia,serif" font-size="16" font-weight="700" fill="#fbf6ed" letter-spacing="0.5"><tspan leaf="">{esc(num)}</tspan></text>'
        f'<text x="50" y="21" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="10" font-weight="600" fill="#b58441" letter-spacing="2"><tspan leaf="">{esc(eyebrow)}</tspan></text>'
        f'<text x="50" y="39" font-family="Songti SC,STSong,SimSun,serif" font-size="18" font-weight="700" fill="#4c231a" letter-spacing="1.5"><tspan leaf="">{esc(title)}</tspan></text>'
        '<circle cx="468" cy="22" r="5" fill="#a3231c" opacity="0.22">'
        '<animate attributeName="r" values="4;8;4" dur="2.6s" repeatCount="indefinite"></animate>'
        '<animate attributeName="opacity" values="0.35;0.08;0.35" dur="2.6s" repeatCount="indefinite"></animate>'
        '</circle>'
        '<circle cx="468" cy="22" r="3" fill="#a3231c"></circle>'
        '<path d="M0 49H480" stroke="#e5d4b6" stroke-width="1"></path>'
        '<path d="M0 49H480" stroke="#a3231c" stroke-width="2" stroke-dasharray="100 380" stroke-linecap="round">'
        '<animate attributeName="stroke-dashoffset" values="100;-380" dur="3.6s" repeatCount="indefinite"></animate>'
        '</path>'
        '<path d="M0 49H130" stroke="#cda466" stroke-width="2" stroke-linecap="round"></path>'
        '</svg>'
        '</section>'
    )


def framed_photo(photo: Dict[str, Any]) -> str:
    src = esc(photo['src'])
    caption = esc(photo.get('caption', ''))
    ratio = esc(photo.get('data_ratio', '0.6666666666666666'))
    cap_html = (
        f'<p style="margin:0;padding:8px 12px;background-color:#3a1c15;color:#f3e6cf;'
        f'font-family:\'PingFang SC\',\'Microsoft YaHei\',sans-serif;font-size:12px;'
        f'line-height:1.5;letter-spacing:0.6px;"><span leaf="">{caption}</span></p>'
        if caption else ''
    )
    return (
        '<section style="margin:18px 5% 0;">'
        '<section style="border-radius:10px;overflow:hidden;border:1px solid #eadbc3;background-color:#fbf6ed;">'
        f'<section style="margin:0;" nodeleaf=""><img src="{src}" class="rich_pages wxw-img" data-ratio="{ratio}" data-w="1080" style="display:block;width:100%;height:auto;border:0;"/></section>'
        + cap_html +
        '</section>'
        '</section>'
    )


def render_quick_view(qv: Dict[str, Any]) -> str:
    items: List[Dict[str, Any]] = qv.get('items', [])
    if not items:
        return ''
    row_h = 70
    header_h = 36
    base_y = 54
    vh = max(212, base_y + len(items) * row_h + 18)
    inner_h = vh - 14
    cover_mid = vh // 2
    cover_slide = vh + 12

    rows_svg = []
    for idx, item in enumerate(items):
        y = base_y + idx * row_h
        rows_svg.append(
            f'<rect x="22" y="{y}" width="38" height="38" rx="7" fill="#f3e5cf" stroke="#d8bc8a" stroke-width="1"></rect>'
            f'<text x="41" y="{y + 25}" text-anchor="middle" font-family="Georgia,serif" font-size="19" font-weight="700" fill="#a3231c"><tspan leaf="">{esc(item.get("num", f"{idx+1:02d}"))}</tspan></text>'
            f'<text x="72" y="{y + 16}" font-family="Songti SC,STSong,SimSun,serif" font-size="16" font-weight="700" fill="#4c231a"><tspan leaf="">{esc(item.get("title", ""))}</tspan></text>'
            f'<text x="72" y="{y + 38}" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="12" fill="#7d5c3e"><tspan leaf="">{esc(item.get("desc", ""))}</tspan></text>'
        )
        if idx < len(items) - 1:
            rows_svg.append(f'<path d="M22 {y + 56}H458" stroke="#e4d2b4" stroke-width="1" stroke-dasharray="4 3"></path>')

    line_y = vh - 26
    return (
        '<section style="margin:22px 5% 0;">'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 {vh}" style="display:block;width:100%;height:auto;overflow:hidden;cursor:pointer;">'
        f'<rect x="1" y="1" width="478" height="{vh - 2}" rx="10" fill="#fbf6ed" stroke="#d4b582" stroke-width="1.2"></rect>'
        f'<rect x="7" y="7" width="466" height="{inner_h}" rx="7" fill="none" stroke="#e8d5b0" stroke-width="0.9"></rect>'
        f'<rect x="1" y="1" width="478" height="{header_h}" rx="10" fill="#a3231c"></rect>'
        '<rect x="1" y="25" width="478" height="12" fill="#a3231c"></rect>'
        '<circle cx="22" cy="19" r="3.5" fill="#e8d5b0"></circle>'
        f'<text x="34" y="24" font-family="Songti SC,STSong,SimSun,serif" font-size="14" font-weight="700" fill="#fbf6ed" letter-spacing="1.8"><tspan leaf="">{esc(qv.get("header_title", "本篇速览"))}</tspan></text>'
        '<text x="458" y="23" text-anchor="end" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="10.5" fill="#f3dfc1" letter-spacing="1"><tspan leaf="">已启封</tspan></text>'
        f'<path d="M14 52V45H21M466 52V45H459M14 {vh-22}V{vh-15}H21M466 {vh-22}V{vh-15}H459" fill="none" stroke="#b58441" stroke-width="1.5"></path>'
        + ''.join(rows_svg) +
        f'<path d="M22 {line_y}H458" stroke="#e8d5b0" stroke-width="2" stroke-linecap="round"></path>'
        f'<path d="M22 {line_y}H458" stroke="#a3231c" stroke-width="2.4" stroke-dasharray="96 340" stroke-linecap="round">'
        '<animate attributeName="stroke-dashoffset" values="96;-340" dur="3.4s" repeatCount="indefinite"></animate>'
        '</path>'
        '<g>'
        f'<animateTransform attributeName="transform" type="translate" begin="click" dur="0.72s" values="0 0;0 -{cover_slide}" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animateTransform>'
        '<animate attributeName="opacity" begin="click" dur="0.62s" values="1;0" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animate>'
        f'<rect x="0" y="0" width="480" height="{vh}" rx="10" fill="#f6ede0" stroke="#cda466" stroke-width="1.4"></rect>'
        f'<rect x="8" y="8" width="464" height="{vh - 16}" rx="7" fill="none" stroke="#d8bc8a" stroke-width="1"></rect>'
        f'<path d="M8 {cover_mid}H472" stroke="#e6d3b3" stroke-width="1" stroke-dasharray="5 4"></path>'
        f'<path d="M16 28V16H28M464 28V16H452M16 {vh-28}V{vh-16}H28M464 {vh-28}V{vh-16}H452" fill="none" stroke="#a3231c" stroke-width="1.5"></path>'
        f'<g transform="translate(8 {vh + 116}) rotate(-80) scale(0.46)">'
        '<g>'
        '<animateTransform attributeName="transform" type="rotate" values="-5 455 46;5 455 46;-5 455 46" dur="3.2s" repeatCount="indefinite"></animateTransform>'
        + SORGHUM_PATHS +
        '</g></g>'
        f'<text x="128" y="{cover_mid - 42}" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" font-weight="600" fill="#a3231c" letter-spacing="2.2"><tspan leaf="">{esc(qv.get("eyebrow", "DIGEST · 精选导览"))}</tspan></text>'
        f'<text x="126" y="{cover_mid - 4}" font-family="Songti SC,STSong,SimSun,serif" font-size="30" font-weight="700" fill="#4c231a" letter-spacing="4"><tspan leaf="">{esc(qv.get("title", "本篇速览"))}</tspan></text>'
        f'<text x="128" y="{cover_mid + 32}" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="14" fill="#7d5c3e" letter-spacing="0.8"><tspan leaf="">{esc(qv.get("prompt", "轻触朱砂印 · 永久展开核心看点"))}</tspan></text>'
        f'<text x="128" y="{cover_mid + 58}" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11.5" fill="#9c7c5c" letter-spacing="0.5"><tspan leaf="">{esc(qv.get("subline", ""))}</tspan></text>'
        f'<polygon points="-60,12 -18,12 -74,{vh - 12} -116,{vh - 12}" fill="#fffdf9" opacity="0.28">'
        '<animateTransform attributeName="transform" type="translate" values="0 0;640 0;640 0" keyTimes="0;0.45;1" dur="4.6s" repeatCount="indefinite"></animateTransform>'
        '</polygon>'
        f'<circle cx="408" cy="{cover_mid}" r="38" fill="#a3231c" opacity="0.14">'
        '<animate attributeName="r" values="34;46;34" dur="2.2s" repeatCount="indefinite"></animate>'
        '<animate attributeName="opacity" values="0.2;0.05;0.2" dur="2.2s" repeatCount="indefinite"></animate>'
        '</circle>'
        f'<circle cx="408" cy="{cover_mid}" r="32" fill="#a3231c"></circle>'
        f'<circle cx="408" cy="{cover_mid}" r="27" fill="none" stroke="#e8d5b0" stroke-width="1.2" stroke-dasharray="3 2"></circle>'
        f'<text x="408" y="{cover_mid + 2}" text-anchor="middle" font-family="Songti SC,STSong,SimSun,serif" font-size="22" font-weight="700" fill="#ffedcb"><tspan leaf="">启</tspan></text>'
        f'<path d="M401 {cover_mid + 13}l7 6 7-6" fill="none" stroke="#ffedcb" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<animateTransform attributeName="transform" type="translate" values="0 -1.5;0 2.5;0 -1.5" dur="1.6s" repeatCount="indefinite"></animateTransform>'
        '</path>'
        '</g>'
        '</svg>'
        '</section>'
    )


def render_reveal_card(card: Dict[str, Any]) -> str:
    theme = card.get('theme', 'light_grid')
    items: List[Dict[str, Any]] = card.get('items', [])
    if theme == 'dark_stack':
        rows = []
        numerals = ['I', 'II', 'III', 'IV']
        for i, item in enumerate(items[:3]):
            y = 48 + i * 40
            is_last = (i == min(len(items), 3) - 1)
            bg = '#6b2e21' if is_last else '#5d2d21'
            stroke = '#cda466' if is_last else '#8d6541'
            num_c = '#e8d5b0' if is_last else '#cda466'
            title_c = '#ffedcb' if is_last else '#fbf6ed'
            desc_x = int(item.get('desc_x', 278 if len(str(item.get('title', ''))) >= 10 else 172))
            rows.append(
                f'<rect x="22" y="{y}" width="436" height="32" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="0.9"></rect>'
                f'<text x="36" y="{y + 21}" font-family="Georgia,serif" font-size="12" font-weight="700" fill="{num_c}"><tspan leaf="">{esc(item.get("num", numerals[i]))}</tspan></text>'
                f'<text x="58" y="{y + 21}" font-family="Songti SC,STSong,SimSun,serif" font-size="14.5" font-weight="700" fill="{title_c}"><tspan leaf="">{esc(item.get("title", ""))}</tspan></text>'
                f'<text x="{desc_x}" y="{y + 21}" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11.5" fill="#e4cda8"><tspan leaf="">{esc(item.get("desc", ""))}</tspan></text>'
            )
        return (
            '<section style="margin:14px 5% 0;">'
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 198" style="display:block;width:100%;height:auto;overflow:hidden;cursor:pointer;">'
            '<rect x="1" y="1" width="478" height="196" rx="10" fill="#4a2219" stroke="#cda466" stroke-width="1.2"></rect>'
            '<rect x="7" y="7" width="466" height="184" rx="7" fill="none" stroke="#855b39" stroke-width="0.9"></rect>'
            f'<text x="22" y="29" font-family="Songti SC,STSong,SimSun,serif" font-size="14" font-weight="700" fill="#e8d5b0" letter-spacing="1.2"><tspan leaf="">{esc(card.get("title", ""))}</tspan></text>'
            f'<text x="458" y="28" text-anchor="end" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="10.5" fill="#cda466"><tspan leaf="">{esc(card.get("header_right", ""))}</tspan></text>'
            '<path d="M22 38H458" stroke="#7d5336" stroke-width="1"></path>'
            + ''.join(rows) +
            f'<text x="240" y="180" text-anchor="middle" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="10.2" fill="#d8bc8a" letter-spacing="0.2"><tspan leaf="">{esc(card.get("footer", ""))}</tspan></text>'
            '<g>'
            '<animateTransform attributeName="transform" type="translate" begin="click" dur="0.65s" values="0 0;500 0" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animateTransform>'
            '<animate attributeName="opacity" begin="click" dur="0.58s" values="1;0" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animate>'
            '<rect x="1" y="1" width="478" height="196" rx="10" fill="#51291f" stroke="#cda466" stroke-width="1.4"></rect>'
            '<rect x="8" y="8" width="464" height="182" rx="7" fill="none" stroke="#9e7444" stroke-width="0.9"></rect>'
            '<polygon points="-70,8 -28,8 -80,190 -122,190" fill="#e8d5b0" opacity="0.16">'
            '<animateTransform attributeName="transform" type="translate" values="0 0;640 0;640 0" keyTimes="0;0.48;1" dur="4.8s" repeatCount="indefinite"></animateTransform>'
            '</polygon>'
            '<rect x="120" y="34" width="168" height="24" rx="12" fill="#633225" stroke="#cda466" stroke-width="1"></rect>'
            f'<text x="204" y="50" text-anchor="middle" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" font-weight="600" fill="#e8d5b0" letter-spacing="0.8"><tspan leaf="">{esc(card.get("cover_tag", "轻触滑开解锁"))}</tspan></text>'
            f'<text x="120" y="102" font-family="Songti SC,STSong,SimSun,serif" font-size="25" font-weight="700" fill="#fbf6ed" letter-spacing="1.2"><tspan leaf="">{esc(card.get("title", ""))}</tspan></text>'
            f'<text x="120" y="132" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="12.5" fill="#e4cda8"><tspan leaf="">{esc(card.get("cover_subtitle", ""))}</tspan></text>'
            '<path d="M120 154H452" stroke="#855b39" stroke-width="1"></path>'
            f'<text x="120" y="174" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" fill="#cda466" letter-spacing="0.6"><tspan leaf="">{esc(card.get("cover_keywords", ""))}</tspan></text>'
            '<circle cx="64" cy="99" r="30" fill="#cda466" opacity="0.18">'
            '<animate attributeName="r" values="26;37;26" dur="2.1s" repeatCount="indefinite"></animate>'
            '<animate attributeName="opacity" values="0.25;0.06;0.25" dur="2.1s" repeatCount="indefinite"></animate>'
            '</circle>'
            '<circle cx="64" cy="99" r="25" fill="#cda466"></circle>'
            '<path d="M68 90l-10 9 10 9" fill="none" stroke="#4a2219" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">'
            '<animateTransform attributeName="transform" type="translate" values="2 0;-3 0;2 0" dur="1.5s" repeatCount="indefinite"></animateTransform>'
            '</path>'
            '</g>'
            '</svg>'
            '</section>'
        )

    # Default: light_grid (2x2 cream card sliding left with 4-edge Border Beam)
    positions = [(20, 46), (248, 46), (20, 106), (248, 106)]
    tiles = []
    for i, item in enumerate(items[:4]):
        tx, ty = positions[i]
        bar_c = '#a3231c' if i < 2 else '#b58441'
        num_c = '#b58441' if i < 2 else '#a3231c'
        tiles.append(
            f'<rect x="{tx}" y="{ty}" width="212" height="50" rx="7" fill="#fffdf9" stroke="#e6d4b7" stroke-width="1"></rect>'
            f'<rect x="{tx}" y="{ty}" width="5" height="50" rx="2.5" fill="{bar_c}"></rect>'
            f'<text x="{tx + 16}" y="{ty + 21}" font-family="Georgia,serif" font-size="13" font-weight="700" fill="{num_c}"><tspan leaf="">{esc(item.get("num", f"{i+1:02d}"))}</tspan></text>'
            f'<text x="{tx + 38}" y="{ty + 21}" font-family="Songti SC,STSong,SimSun,serif" font-size="15" font-weight="700" fill="#4c231a"><tspan leaf="">{esc(item.get("title", ""))}</tspan></text>'
            f'<text x="{tx + 16}" y="{ty + 40}" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11.5" fill="#7d5c3e"><tspan leaf="">{esc(item.get("desc", ""))}</tspan></text>'
        )
    return (
        '<section style="margin:14px 5% 0;">'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 198" style="display:block;width:100%;height:auto;overflow:hidden;cursor:pointer;">'
        '<rect x="1" y="1" width="478" height="196" rx="10" fill="#fbf6ed" stroke="#d4b582" stroke-width="1.2"></rect>'
        f'<text x="20" y="27" font-family="Songti SC,STSong,SimSun,serif" font-size="14" font-weight="700" fill="#a3231c" letter-spacing="1.2"><tspan leaf="">{esc(card.get("title", ""))}</tspan></text>'
        f'<text x="460" y="26" text-anchor="end" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="10.5" fill="#9c7c5c"><tspan leaf="">{esc(card.get("header_right", ""))}</tspan></text>'
        '<path d="M20 36H460" stroke="#e4d2b4" stroke-width="1"></path>'
        + ''.join(tiles) +
        '<rect x="20" y="166" width="440" height="22" rx="4" fill="#f2e4ce"></rect>'
        f'<text x="240" y="181" text-anchor="middle" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" font-weight="600" fill="#51291f" letter-spacing="0.4"><tspan leaf="">{esc(card.get("footer", ""))}</tspan></text>'
        '<g>'
        '<animateTransform attributeName="transform" type="translate" begin="click" dur="0.65s" values="0 0;-500 0" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animateTransform>'
        '<animate attributeName="opacity" begin="click" dur="0.58s" values="1;0" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animate>'
        '<rect x="1" y="1" width="478" height="196" rx="10" fill="#fbf6ed" stroke="#dfd0b6" stroke-width="1.4"></rect>'
        '<rect x="2" y="2" width="476" height="194" rx="9" fill="none" stroke="#a3231c" stroke-width="2.4" stroke-dasharray="140 1208" stroke-linecap="round">'
        '<animate attributeName="stroke-dashoffset" values="0;-1348" dur="4.2s" repeatCount="indefinite"></animate>'
        '</rect>'
        '<rect x="2" y="2" width="476" height="194" rx="9" fill="none" stroke="#cda466" stroke-width="2" stroke-dasharray="70 1278" stroke-linecap="round" opacity="0.9">'
        '<animate attributeName="stroke-dashoffset" values="-674;-2022" dur="4.2s" repeatCount="indefinite"></animate>'
        '</rect>'
        '<rect x="26" y="34" width="166" height="24" rx="12" fill="#f2e4ce" stroke="#d8bc8a" stroke-width="1"></rect>'
        f'<text x="109" y="50" text-anchor="middle" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" font-weight="600" fill="#a3231c" letter-spacing="0.8"><tspan leaf="">{esc(card.get("cover_tag", "轻触滑开解锁"))}</tspan></text>'
        f'<text x="26" y="102" font-family="Songti SC,STSong,SimSun,serif" font-size="25" font-weight="700" fill="#4c231a" letter-spacing="1.2"><tspan leaf="">{esc(card.get("title", ""))}</tspan></text>'
        f'<text x="26" y="132" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="12.5" fill="#7d5c3e"><tspan leaf="">{esc(card.get("cover_subtitle", ""))}</tspan></text>'
        '<path d="M26 154H356" stroke="#e4d2b4" stroke-width="1"></path>'
        f'<text x="26" y="174" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" fill="#9c7c5c" letter-spacing="0.6"><tspan leaf="">{esc(card.get("cover_keywords", ""))}</tspan></text>'
        '<circle cx="416" cy="99" r="30" fill="#a3231c" opacity="0.14">'
        '<animate attributeName="r" values="26;37;26" dur="2.1s" repeatCount="indefinite"></animate>'
        '<animate attributeName="opacity" values="0.2;0.05;0.2" dur="2.1s" repeatCount="indefinite"></animate>'
        '</circle>'
        '<circle cx="416" cy="99" r="25" fill="#a3231c"></circle>'
        '<path d="M412 90l10 9-10 9" fill="none" stroke="#fbf6ed" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">'
        '<animateTransform attributeName="transform" type="translate" values="-2 0;3 0;-2 0" dur="1.5s" repeatCount="indefinite"></animateTransform>'
        '</path>'
        '</g>'
        '</svg>'
        '</section>'
    )


def render_gallery(gallery: Dict[str, Any]) -> str:
    items = gallery.get('items', [])
    if not items:
        return ''
    hint = esc(gallery.get('hint_title', f'现场实拍画廊 · 左右滑动切换（{len(items)} 张）'))
    tip = esc(gallery.get('footer_tip', '轻触任意图片可全屏放大查看细节'))
    slides = []
    for i, item in enumerate(items):
        mr = '0' if i == len(items) - 1 else '12px'
        ratio = esc(item.get('data_ratio', '0.6666666666666666'))
        slides.append(
            f'<section style="width:84%;display:inline-block;vertical-align:top;white-space:normal;margin-right:{mr};border-radius:10px;overflow:hidden;border:1px solid #e7d8be;background-color:#fbf6ed;">'
            f'<section style="margin:0;" nodeleaf=""><img src="{esc(item["src"])}" class="rich_pages wxw-img" data-ratio="{ratio}" data-w="1080" style="display:block;width:100%;height:auto;border:0;"/></section>'
            f'<p style="margin:0;padding:10px 12px;font-family:\'PingFang SC\',\'Microsoft YaHei\',sans-serif;font-size:12px;line-height:1.55;color:#51291f;letter-spacing:0.4px;"><span leaf="">{esc(item.get("caption", ""))}</span></p>'
            '</section>'
        )
    return (
        '<section style="margin:14px 5% 6px;">'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 34" style="display:block;width:100%;height:auto;overflow:hidden;">'
        '<rect x="0" y="3" width="480" height="28" rx="14" fill="#fbf6ed" stroke="#e4d2b4" stroke-width="1"></rect>'
        '<circle cx="20" cy="17" r="3" fill="#a3231c"></circle>'
        f'<text x="32" y="21" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11.5" font-weight="600" fill="#51291f" letter-spacing="0.8"><tspan leaf="">{hint}</tspan></text>'
        '<g>'
        '<animateTransform attributeName="transform" type="translate" values="0 0;10 0;0 0" dur="1.8s" repeatCount="indefinite" calcMode="spline" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"></animateTransform>'
        '<path d="M430 12l5 5-5 5M440 12l5 5-5 5M450 12l5 5-5 5" fill="none" stroke="#b58441" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"></path>'
        '</g>'
        '</svg>'
        '</section>'
        '<section style="overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch;padding:4px 5% 12px;font-size:0;">'
        + ''.join(slides) +
        '</section>'
        f'<p style="margin:0 5% 0;text-align:center;font-family:\'PingFang SC\',\'Microsoft YaHei\',sans-serif;font-size:11px;color:#9c7c5c;letter-spacing:0.6px;"><span leaf="">{tip}</span></p>'
    )


def render_body(cfg: Dict[str, Any]) -> str:
    meta = cfg.get('meta', {})
    top_gif = cfg.get('top_gif', {})
    gif_src = esc(top_gif.get('src', 'images/top_banner.gif'))
    gif_alt = esc(top_gif.get('alt', meta.get('author', '印象衡水老白干')))
    gif_ratio = esc(top_gif.get('data_ratio', '0.20875'))
    gif_w = esc(top_gif.get('data_w', '800'))

    parts = [
        # Module 0 — Untouched top GIF
        f'<span leaf=""><img src="{gif_src}" alt="{gif_alt}" class="rich_pages wxw-img" data-ratio="{gif_ratio}" data-w="{gif_w}" style="display:block;width:100%;height:auto;border:0;"/></span>',
        # Module 1 — Masthead
        '<section style="padding:18px 5% 0;">'
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 78" style="display:block;width:100%;height:auto;overflow:hidden;">'
        '<path d="M20 20H142" stroke="#d8bc8a" stroke-width="1" stroke-dasharray="122 122">'
        '<animate attributeName="stroke-dashoffset" values="122;0" dur="1.1s" fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1"></animate>'
        '</path>'
        '<path d="M338 20H460" stroke="#d8bc8a" stroke-width="1" stroke-dasharray="122 122">'
        '<animate attributeName="stroke-dashoffset" values="-122;0" dur="1.1s" fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1"></animate>'
        '</path>'
        '<rect x="148" y="8" width="184" height="24" rx="12" fill="#fbf6ed" stroke="#d4b582" stroke-width="1"></rect>'
        '<circle cx="164" cy="20" r="3" fill="#a3231c">'
        '<animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"></animate>'
        '</circle>'
        f'<text x="246" y="24" text-anchor="middle" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" font-weight="600" fill="#8f1e18" letter-spacing="1.4"><tspan leaf="">{esc(meta.get("masthead_badge", "印象衡水老白干 · 专题纪实"))}</tspan></text>'
        '<polygon points="148,8 168,8 156,32 136,32" fill="#ffffff" opacity="0.48">'
        '<animateTransform attributeName="transform" type="translate" values="0 0;190 0;190 0" keyTimes="0;0.38;1" dur="4.2s" repeatCount="indefinite"></animateTransform>'
        '</polygon>'
        f'<text x="240" y="60" text-anchor="middle" font-family="Songti SC,STSong,SimSun,serif" font-size="15" font-weight="600" fill="#8c694c" letter-spacing="1.2"><tspan leaf="">{esc(meta.get("subtitle", ""))}</tspan></text>'
        '</svg>'
        '</section>',
    ]

    if meta.get('lead_text'):
        parts.append(
            '<section style="margin:6px 5% 0;border-radius:10px;overflow:hidden;border:1px solid #eadbc3;background-color:#fbf6ed;">'
            + border_beam_line(reverse=False) +
            '<section style="padding:14px 16px 14px;">'
            f'<p style="margin:0 0 8px;font-family:\'PingFang SC\',\'Microsoft YaHei\',sans-serif;font-size:11px;font-weight:600;color:#a3231c;letter-spacing:1.8px;"><span leaf="">{esc(meta.get("lead_eyebrow", "卷首导读"))}</span></p>'
            f'<p style="margin:0;text-indent:2em;text-align:justify;font-family:\'Songti SC\',STSong,SimSun,serif;font-size:16.5px;line-height:1.85;font-weight:600;color:#51291f;"><span leaf="">{esc(meta["lead_text"])}</span></p>'
            '</section>'
            + border_beam_line(reverse=True) +
            '</section>'
        )

    if cfg.get('hero_photo'):
        parts.append(framed_photo(cfg['hero_photo']))

    if cfg.get('quick_view'):
        parts.append(render_quick_view(cfg['quick_view']))

    for sec in cfg.get('sections', []):
        parts.append(chapter_header_svg(sec.get('num', ''), sec.get('title', ''), sec.get('eyebrow', '')))
        for p in sec.get('paragraphs', []):
            parts.append(
                f'<p style="margin:0 5% 0;text-align:justify;text-indent:2em;color:#2e2a27;font-size:15.5px;line-height:1.95;letter-spacing:0.4px;"><span leaf="">{esc(p)}</span></p>'
            )
        if sec.get('photo'):
            parts.append(framed_photo(sec['photo']))
        if sec.get('reveal_card'):
            parts.append(render_reveal_card(sec['reveal_card']))
        if sec.get('gallery'):
            parts.append(render_gallery(sec['gallery']))

    closing = cfg.get('closing')
    if closing:
        parts.append(chapter_header_svg(closing.get('num', ''), closing.get('title', ''), closing.get('eyebrow', '')))
        if closing.get('paragraphs'):
            inner = ''.join(
                f'<p style="margin:0;text-align:justify;text-indent:2em;color:#4c231a;font-family:\'Songti SC\',STSong,SimSun,serif;font-size:15.5px;line-height:1.95;letter-spacing:0.4px;"><span leaf="">{esc(p)}</span></p>'
                for p in closing['paragraphs']
            )
            parts.append(
                '<section style="margin:0 5% 0;border-left:3.5px solid #a3231c;background-color:#fbf6ed;border-radius:0 10px 10px 0;padding:14px 16px;">'
                + inner +
                '</section>'
            )
        seal = closing.get('seal_card')
        if seal:
            parts.append(
                '<section style="margin:18px 5% 0;">'
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 166" style="display:block;width:100%;height:auto;overflow:hidden;cursor:pointer;">'
                '<rect x="1" y="1" width="478" height="164" rx="10" fill="#fbf6ed" stroke="#cda466" stroke-width="1.4"></rect>'
                '<rect x="8" y="8" width="464" height="150" rx="7" fill="none" stroke="#e4d2b4" stroke-width="1"></rect>'
                '<g transform="translate(-8 176) rotate(-66) scale(0.32)"><g>'
                '<animateTransform attributeName="transform" type="rotate" values="-4 455 46;4 455 46;-4 455 46" dur="3.6s" repeatCount="indefinite"></animateTransform>'
                + SORGHUM_PATHS +
                '</g></g>'
                '<g transform="translate(488 176) scale(-0.32,0.32) rotate(-66)"><g>'
                '<animateTransform attributeName="transform" type="rotate" values="-4 455 46;4 455 46;-4 455 46" dur="3.6s" repeatCount="indefinite"></animateTransform>'
                + SORGHUM_PATHS +
                '</g></g>'
                '<circle cx="240" cy="68" r="40" fill="none" stroke="#cda466" stroke-width="1.2" opacity="0.45">'
                '<animate attributeName="r" values="36;54;36" dur="3s" repeatCount="indefinite"></animate>'
                '<animate attributeName="opacity" values="0.5;0.08;0.5" dur="3s" repeatCount="indefinite"></animate>'
                '</circle>'
                '<circle cx="240" cy="68" r="46" fill="none" stroke="#b58441" stroke-width="0.8" opacity="0.25">'
                '<animate attributeName="r" values="42;64;42" dur="3s" begin="0.6s" repeatCount="indefinite"></animate>'
                '<animate attributeName="opacity" values="0.3;0.04;0.3" dur="3s" begin="0.6s" repeatCount="indefinite"></animate>'
                '</circle>'
                '<g transform="rotate(-4 240 68)">'
                '<rect x="206" y="34" width="68" height="68" rx="6" fill="#a3231c"></rect>'
                '<rect x="210" y="38" width="60" height="60" rx="4" fill="none" stroke="#ffedcb" stroke-width="1.4"></rect>'
                f'<text x="240" y="62" text-anchor="middle" font-family="Songti SC,STSong,SimSun,serif" font-size="16" font-weight="700" fill="#ffedcb" letter-spacing="2"><tspan leaf="">{esc(seal.get("seal_top", "老白干"))}</tspan></text>'
                f'<text x="240" y="86" text-anchor="middle" font-family="Songti SC,STSong,SimSun,serif" font-size="18" font-weight="700" fill="#ffedcb" letter-spacing="4"><tspan leaf="">{esc(seal.get("seal_bottom", "共创"))}</tspan></text>'
                '</g>'
                f'<text x="240" y="130" text-anchor="middle" font-family="Songti SC,STSong,SimSun,serif" font-size="15.5" font-weight="700" fill="#4c231a" letter-spacing="1.2"><tspan leaf="">{esc(seal.get("revealed_title", ""))}</tspan></text>'
                f'<text x="240" y="149" text-anchor="middle" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" fill="#8c694c" letter-spacing="1.2"><tspan leaf="">{esc(seal.get("revealed_sub", ""))}</tspan></text>'
                '<g>'
                '<animateTransform attributeName="transform" type="translate" begin="click" dur="0.6s" values="0 0;0 -180" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animateTransform>'
                '<animate attributeName="opacity" begin="click" dur="0.5s" values="1;0" fill="freeze" restart="never" calcMode="spline" keySplines="0.22 1 0.36 1"></animate>'
                '<rect x="1" y="1" width="478" height="164" rx="10" fill="#f6ede0" stroke="#cda466" stroke-width="1.3"></rect>'
                '<rect x="12" y="12" width="456" height="142" rx="7" fill="none" stroke="#b58441" stroke-width="1.2" stroke-dasharray="6 4"></rect>'
                '<circle cx="240" cy="68" r="34" fill="#a3231c" opacity="0.14">'
                '<animate attributeName="r" values="30;44;30" dur="2.1s" repeatCount="indefinite"></animate>'
                '<animate attributeName="opacity" values="0.22;0.05;0.22" dur="2.1s" repeatCount="indefinite"></animate>'
                '</circle>'
                '<rect x="212" y="40" width="56" height="56" rx="8" fill="#a3231c"></rect>'
                '<rect x="216" y="44" width="48" height="48" rx="6" fill="none" stroke="#ffedcb" stroke-width="1.2" stroke-dasharray="3 2"></rect>'
                '<text x="240" y="77" text-anchor="middle" font-family="Songti SC,STSong,SimSun,serif" font-size="28" font-weight="700" fill="#ffedcb"><tspan leaf="">印</tspan></text>'
                f'<text x="240" y="126" text-anchor="middle" font-family="Songti SC,STSong,SimSun,serif" font-size="16" font-weight="700" fill="#51291f" letter-spacing="1.5"><tspan leaf="">{esc(seal.get("cover_prompt", "轻触此处 · 落印共创"))}</tspan></text>'
                f'<text x="240" y="145" text-anchor="middle" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="11" fill="#9c7c5c" letter-spacing="0.8"><tspan leaf="">{esc(seal.get("cover_sub", ""))}</tspan></text>'
                '</g>'
                '</svg>'
                '</section>'
            )
        footer_label = closing.get('footer_label', '印象衡水老白干 · 轻触高粱穗互动')
        parts.append(
            '<section style="margin:12px 5% 0;">'
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 62" style="display:block;width:100%;height:auto;overflow:hidden;cursor:pointer;">'
            '<g>'
            '<rect width="480" height="62" fill="transparent"></rect>'
            '<animateTransform attributeName="transform" type="translate" begin="click" dur="0.75s" values="0 0;0 -7;0 2;0 0" calcMode="spline" keySplines="0.22 1 0.36 1;0.4 0 0.6 1;0.4 0 0.6 1"></animateTransform>'
            '<g transform="translate(0 10) scale(0.7)"><g>'
            '<animateTransform attributeName="transform" type="rotate" values="-4 423 46;4 423 46;-4 423 46" dur="3.6s" repeatCount="indefinite"></animateTransform>'
            + SORGHUM_PATHS +
            '</g></g>'
            '<path d="M0 42H296" stroke="#d9bc90" stroke-width="1.4"></path>'
            '<path d="M0 42H296" stroke="#aa3020" stroke-width="2.6" stroke-dasharray="296 296" stroke-linecap="round">'
            '<animate attributeName="stroke-dashoffset" values="296;0;-296;-296" keyTimes="0;.43;.83;1" dur="3.6s" repeatCount="indefinite"></animate>'
            '</path>'
            '<circle cx="0" cy="42" r="4" fill="#bf8938">'
            '<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.04;.4;.45;1" dur="3.6s" repeatCount="indefinite"></animate>'
            '</circle>'
            f'<text x="0" y="26" font-family="PingFang SC,Microsoft YaHei,sans-serif" font-size="10.5" fill="#9c7c5c" letter-spacing="1.6"><tspan leaf="">{esc(footer_label)}</tspan></text>'
            '</g>'
            '</svg>'
            '</section>'
        )

    return (
        '<section id="wechat-content" style="max-width:650px;padding-bottom:28px;margin:0 auto;background-color:#fff;color:#2e2a27;'
        'font-family:-apple-system,BlinkMacSystemFont,\'PingFang SC\',\'Microsoft YaHei\',sans-serif;'
        'font-size:16px;line-height:1.95;letter-spacing:0.5px;overflow-wrap:break-word;">'
        + ''.join(parts) +
        '</section>'
    )


def render_preview(cfg: Dict[str, Any], body_html: str) -> str:
    meta = cfg.get('meta', {})
    author = esc(meta.get('author', '印象衡水老白干'))
    title = esc(meta.get('title', '公众号交互排版预览'))
    pub_time = esc(meta.get('publish_time', ''))
    gif_src = esc(cfg.get('top_gif', {}).get('src', 'images/top_banner.gif'))

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{author} · 交互排版预览</title>
<style>
  :root {{
    --bg: #f4efe6;
    --paper: #ffffff;
    --ink: #2e2a27;
    --wine: #4c231a;
    --crimson: #a3231c;
    --gold: #b58441;
    --muted: #7c6958;
    --border: #e3d6c1;
    --ease: cubic-bezier(0.22, 1, 0.36, 1);
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
    -webkit-font-smoothing: antialiased;
    padding-bottom: 72px;
  }}
  .toolbar {{
    position: sticky; top: 0; z-index: 30;
    background: rgba(255, 253, 249, 0.88);
    backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
    border-bottom: 1px solid var(--border);
    padding: 12px 20px; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  }}
  .tb-left {{ display: flex; align-items: center; gap: 10px; }}
  .brand-dot {{ width: 9px; height: 9px; border-radius: 50%; background: var(--crimson); flex-shrink: 0; }}
  .tb-title {{ font-size: 14px; font-weight: 600; color: var(--wine); }}
  .tb-meta {{ font-size: 12px; color: var(--muted); }}
  .tb-actions {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .seg {{ display: inline-flex; background: #ece3d4; padding: 3px; border-radius: 9px; gap: 2px; }}
  .seg button {{ border: 0; background: transparent; padding: 6px 11px; border-radius: 7px; font-size: 12px; font-weight: 500; color: #5e4b3c; cursor: pointer; transition: background 180ms var(--ease), color 180ms var(--ease); }}
  .seg button.active {{ background: #fff; color: var(--wine); box-shadow: 0 1px 3px rgba(76,35,26,.1); }}
  .btn {{ border: 1px solid var(--border); background: #fffdf9; color: var(--wine); font-size: 12.5px; font-weight: 600; padding: 7px 13px; border-radius: 9px; cursor: pointer; transition: transform 140ms var(--ease), background 180ms var(--ease), border-color 180ms var(--ease); }}
  .btn:hover {{ border-color: var(--gold); background: #fbf6ed; }}
  .btn:active {{ transform: scale(0.97); }}
  .btn-primary {{ border: 0; background: var(--crimson); color: #fffdf9; }}
  .btn-primary:hover {{ background: #8f1e18; border-color: transparent; }}
  .btn.done {{ background: #2f5e47; border-color: #2f5e47; color: #fff; }}
  .stage {{ display: flex; justify-content: center; padding: 24px 16px 0; }}
  .wechat-shell {{ width: 677px; max-width: 100%; background: var(--paper); border: 1px solid var(--border); border-radius: 16px; box-shadow: 0 14px 44px rgba(76,35,26,.08); overflow: hidden; transition: width 260ms var(--ease); }}
  .wechat-shell.mobile {{ width: 390px; }}
  .article-head {{ padding: 26px 28px 14px; border-bottom: 1px solid #f2ebe0; }}
  .wechat-shell.mobile .article-head {{ padding: 20px 18px 12px; }}
  .rich_media_title {{ margin: 0 0 12px; font-size: 22px; line-height: 1.42; font-weight: 600; color: #1f1b18; }}
  .wechat-shell.mobile .rich_media_title {{ font-size: 19px; }}
  .rich_media_meta_list {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; font-size: 13.5px; color: #8c7a6b; }}
  .meta-nickname {{ color: #576b95; font-weight: 500; }}
  .helper-note {{ max-width: 677px; margin: 20px auto 0; padding: 14px 18px; border-radius: 12px; background: #fffdf9; border: 1px solid var(--border); font-size: 12.5px; line-height: 1.75; color: #5e4b3c; }}
  .helper-note strong {{ color: var(--wine); }}
  .helper-note code {{ background: #f3ebde; color: var(--crimson); padding: 1px 5px; border-radius: 4px; font-size: 12px; }}
  @media (max-width: 640px) {{
    .toolbar {{ padding: 10px 12px; }}
    .tb-meta {{ display: none; }}
    .stage {{ padding: 14px 8px 0; }}
    .helper-note {{ margin: 16px 8px 0; }}
  }}
</style>
</head>
<body>
  <header class="toolbar">
    <div class="tb-left">
      <span class="brand-dot"></span>
      <span class="tb-title">{author} · 交互排版预览</span>
      <span class="tb-meta">顶部原版 GIF 未改动 · 零 JS · 零 SVG id 纯微信交互</span>
    </div>
    <div class="tb-actions">
      <div class="seg" role="group" aria-label="视图宽度切换">
        <button id="btnDesktop" class="active" type="button">桌面 677px</button>
        <button id="btnMobile" type="button">手机 390px</button>
      </div>
      <button id="btnReset" class="btn" type="button">重置所有交互</button>
      <button id="btnCopyRich" class="btn btn-primary" type="button">复制公众号富文本</button>
      <button id="btnCopySource" class="btn" type="button">复制纯微信源码</button>
    </div>
  </header>

  <main class="stage">
    <article class="wechat-shell" id="wechatShell">
      <div class="article-head">
        <h1 class="rich_media_title">{title}</h1>
        <div class="rich_media_meta_list">
          <span>{author}</span>
          <span class="meta-nickname">{author}</span>
          <span>{pub_time}</span>
        </div>
      </div>
      <div id="contentMount">{body_html}</div>
    </article>
  </main>

  <section class="helper-note">
    <strong>发布与兼容性说明：</strong><br />
    1. 顶部品牌 GIF <code>{gif_src}</code> 已原样保留，未作裁切、替换或叠加。<br />
    2. 正文容器 <code>#wechat-content</code> 内保持 <strong>零 &lt;script&gt;、零 &lt;style&gt;、零 SVG id、零渐变/滤镜/蒙版</strong>，兼容微信公众号原生白名单。<br />
    3. 本地复制粘贴到公众号后台后，按需将 <code>images/</code> 路径替换为素材库外链，并在手机微信「预览」中终审点击手感。
  </section>

<script>
  const shell = document.getElementById('wechatShell');
  const mount = document.getElementById('contentMount');
  const initialMarkup = mount.innerHTML;
  const btnDesktop = document.getElementById('btnDesktop');
  const btnMobile = document.getElementById('btnMobile');
  const btnReset = document.getElementById('btnReset');
  const btnCopyRich = document.getElementById('btnCopyRich');
  const btnCopySource = document.getElementById('btnCopySource');

  btnDesktop.addEventListener('click', () => {{ shell.classList.remove('mobile'); btnDesktop.classList.add('active'); btnMobile.classList.remove('active'); }});
  btnMobile.addEventListener('click', () => {{ shell.classList.add('mobile'); btnMobile.classList.add('active'); btnDesktop.classList.remove('active'); }});

  function flashButton(btn, label) {{
    const orig = btn.dataset.origLabel || btn.textContent;
    btn.dataset.origLabel = orig;
    btn.classList.add('done');
    btn.textContent = label;
    clearTimeout(btn._t);
    btn._t = setTimeout(() => {{ btn.classList.remove('done'); btn.textContent = orig; }}, 2200);
  }}

  btnReset.addEventListener('click', () => {{
    mount.innerHTML = initialMarkup;
    flashButton(btnReset, '已重置所有交互');
  }});

  btnCopyRich.addEventListener('click', async () => {{
    const target = document.getElementById('wechat-content');
    let ok = false;
    try {{
      if (navigator.clipboard && window.ClipboardItem) {{
        await navigator.clipboard.write([new ClipboardItem({{
          'text/html': new Blob([target.outerHTML], {{ type: 'text/html' }}),
          'text/plain': new Blob([target.innerText], {{ type: 'text/plain' }})
        }})]);
        ok = true;
      }}
    }} catch (e) {{ ok = false; }}
    if (!ok) {{
      const range = document.createRange();
      range.selectNodeContents(target);
      const sel = window.getSelection();
      sel.removeAllRanges(); sel.addRange(range);
      ok = document.execCommand('copy');
      sel.removeAllRanges();
    }}
    if (ok) flashButton(btnCopyRich, '已复制富文本');
  }});

  btnCopySource.addEventListener('click', async () => {{
    const src = document.getElementById('wechat-content').outerHTML;
    let ok = false;
    try {{ await navigator.clipboard.writeText(src); ok = true; }} catch (e) {{
      const ta = document.createElement('textarea');
      ta.value = src; ta.style.position = 'fixed'; ta.style.left = '-9999px';
      document.body.appendChild(ta); ta.select(); ok = document.execCommand('copy'); document.body.removeChild(ta);
    }}
    if (ok) flashButton(btnCopySource, '已复制纯微信源码');
  }});
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description='Render WeChat interactive layout for 印象衡水老白干.')
    parser.add_argument('--config', required=True, help='Path to article JSON config')
    parser.add_argument('--out-dir', required=True, help='Output directory')
    parser.add_argument('--no-copy-top-gif', action='store_true', help='Do not auto-copy default top_banner.gif')
    args = parser.parse_args()

    cfg_path = Path(args.config)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    images_dir = out_dir / 'images'
    images_dir.mkdir(parents=True, exist_ok=True)

    cfg = json.loads(cfg_path.read_text(encoding='utf-8'))

    top_gif = cfg.setdefault('top_gif', {})
    src_val = top_gif.get('src', 'images/top_banner.gif')
    if not src_val:
        src_val = 'images/top_banner.gif'
        top_gif['src'] = src_val

    if not args.no_copy_top_gif and not src_val.startswith(('http://', 'https://', 'data:')):
        target_gif = out_dir / src_val
        if not target_gif.exists() and DEFAULT_TOP_GIF.exists():
            target_gif.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(DEFAULT_TOP_GIF, target_gif)
            print(f'Copied default top banner GIF -> {target_gif}')

    body_html = render_body(cfg)
    preview_html = render_preview(cfg, body_html)

    pure_path = out_dir / 'wechat_body_pure.html'
    preview_path = out_dir / 'wechat_preview.html'
    pure_path.write_text(body_html, encoding='utf-8')
    preview_path.write_text(preview_html, encoding='utf-8')
    print(f'Wrote {pure_path} ({len(body_html)} chars)')
    print(f'Wrote {preview_path} ({preview_path.stat().st_size} bytes)')


if __name__ == '__main__':
    main()
