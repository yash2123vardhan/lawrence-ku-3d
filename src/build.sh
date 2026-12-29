#!/usr/bin/env bash
# Joins the source files into ../index.html
set -e
cd "$(dirname "$0")"
cat head.html p0_data.js p0b_west.js p0c_strips.js p0d_campus.js p1_lib.js p2_tex.js p3_land.js p4_ku.js p4b_sites.js p5_town.js p6_life.js p7_scene.js p8_ui.js > ../index.html; printf '</script>\n</body></html>\n' >> ../index.html
