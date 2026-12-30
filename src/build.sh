#!/usr/bin/env bash
# Joins the source files into ../index.html
set -e
cd "$(dirname "$0")"
cat head.html p0_data.js p0b_west.js p0c_strips.js p0d_campus.js p0e_real.js p0f_sw.js p1_lib.js p2_tex.js p3_land.js p4_ku.js p4b_sites.js p4c_lmh.js p4d_orchards.js p4e_west.js p4g_greens.js p4f_engr.js p4h_fountain.js p4j_sixth.js p4i_walmart.js p4m_sixth2.js p4k_hartford.js p4l_halls.js p5_town.js p5b_down.js p5c_shops.js p5f_fronts.js p5d_river.js p5e_north.js p6_life.js p6n_north.js p6r_real.js p6p_play.js p6s_life2.js p7_scene.js p7b_life.js p7c_storm.js p8_ui.js > ../index.html; printf '</script>\n' >> ../index.html; printf '</body></html>\n' >> ../index.html
sed -i "s/__VER__/$(cat ../version.txt)/" ../index.html
