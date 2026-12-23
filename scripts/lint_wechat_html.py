#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero-dependency WeChat Official Account HTML/SVG whitelist verifier.
"""

import argparse
import re
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description='Lint WeChat MP interactive HTML body.')
    parser.add_argument('html_file', help='Path to wechat_body_pure.html')
    parser.add_argument('--images-dir', default='', help='Optional directory containing local images to verify')
    parser.add_argument('--no-require-top-gif', action='store_true', help='Skip asserting first image is a GIF')
    args = parser.parse_args()

    html_path = Path(args.html_file)
    if not html_path.is_file():
        print(f'FAIL: file not found: {html_path}')
        sys.exit(1)

    content = html_path.read_text(encoding='utf-8')
    low = content.lower()
    checks = []

    def add(name: str, ok: bool, detail: str = '') -> None:
        checks.append((name, ok, detail))

    add('no_script_tag', '<script' not in low)
    add('no_style_tag', '<style' not in low)
    add('no_inline_event_handlers', not re.search(r'\son[a-z]+\s*=', low))
    add('no_javascript_uri', 'javascript:' not in low)
    add('no_linearGradient', 'lineargradient' not in low)
    add('no_radialGradient', 'radialgradient' not in low)
    add('no_clipPath', 'clippath' not in low)
    add('no_mask', '<mask' not in low)
    add('no_filter', '<filter' not in low)
    add('no_foreignObject', 'foreignobject' not in low)
    add('no_url_hash_ref', 'url(#' not in low)

    svgs = re.findall(r'<svg\b[^>]*>.*?</svg>', content, re.S | re.I)
    svg_ids = [m for svg in svgs for m in re.findall(r'\bid\s*=', svg, re.I)]
    add('no_id_in_svg', len(svg_ids) == 0, f'svg_count={len(svgs)}, id_hits={len(svg_ids)}')

    svg_open_tags = re.findall(r'<svg\b[^>]*>', content, re.I)
    bad_xmlns = sum(1 for t in svg_open_tags if 'xmlns="http://www.w3.org/2000/svg"' not in t)
    bad_vb = sum(1 for t in svg_open_tags if 'viewbox=' not in t.lower())
    bad_ov = sum(1 for t in svg_open_tags if 'overflow:hidden' not in t.replace(' ', '').lower())
    add('svg_xmlns_present', bad_xmlns == 0, f'missing={bad_xmlns}')
    add('svg_viewBox_present', bad_vb == 0, f'missing={bad_vb}')
    add('svg_overflow_hidden', bad_ov == 0, f'missing={bad_ov}')

    imgs = re.findall(r'<img\b[^>]*>', content, re.I)
    add('has_images', len(imgs) > 0, f'img_count={len(imgs)}')

    if imgs and not args.no_require_top_gif:
        first_src_m = re.search(r'src="([^"]+)"', imgs[0], re.I)
        first_src = first_src_m.group(1) if first_src_m else ''
        ok_gif = (
            ('.gif' in first_src.lower() or first_src.startswith('data:image/gif'))
            and 'data-ratio=' in imgs[0].lower()
            and 'data-w=' in imgs[0].lower()
        )
        add('first_img_is_top_gif', ok_gif, f'src={first_src}')

    if args.images_dir:
        img_root = Path(args.images_dir)
        base_parent = img_root.parent
        missing = []
        for tag in imgs:
            m = re.search(r'src="([^"]+)"', tag, re.I)
            if not m:
                continue
            src = m.group(1)
            if src.startswith(('http://', 'https://', 'data:')):
                continue
            cand1 = base_parent / src
            cand2 = img_root / Path(src).name
            if not ((cand1.is_file() and cand1.stat().st_size > 0) or (cand2.is_file() and cand2.stat().st_size > 0)):
                missing.append(src)
        add('local_images_exist', len(missing) == 0, f'missing={missing}')

    failed = 0
    for name, ok, detail in checks:
        status = 'PASS' if ok else 'FAIL'
        if not ok:
            failed += 1
        suffix = f' ({detail})' if detail else ''
        print(f'  {status}: {name}{suffix}')

    if failed:
        print(f'\nRESULT: FAILED ({failed}/{len(checks)} checks failed)')
        sys.exit(1)
    print(f'\nRESULT: ALL {len(checks)} CHECKS PASSED')


if __name__ == '__main__':
    main()
