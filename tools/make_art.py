# Copyright (C) 2026 boyaloxer
# SPDX-License-Identifier: GPL-2.0-only
"""Draws the frames and the background that come with Custom Art: python3 tools/make_art.py, with wow-mobile beside this folder
(needs pillow, numpy, scipy, cairocffi). Everything is drawn here, nothing is taken from anywhere."""
import math, os, random, subprocess, sys
import numpy as np, cairocffi as ca
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt
HERE = os.path.dirname(os.path.abspath(__file__)); TO = os.path.join(HERE, "..", "Art")
def surf(draw, w, h):
    s = ca.ImageSurface(ca.FORMAT_ARGB32, w, h); draw(ca.Context(s))
    return np.frombuffer(s.get_data(), np.uint8).reshape(h, w, 4).astype(float)[..., [2, 1, 0, 3]] / 255
def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2); c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
def oak(name, W, H, hole_, left, runes_, stud): # hole_: x, y, w, h of the screen; left: where the wood begins; runes_: first, step, how many
    ox, oy, ow, oh = hole_; rng = np.random.default_rng(4); side_ = ox - left; k = side_ / 114
    shape = lambda f: surf(lambda c: (c.set_source_rgb(1, 1, 1), f(c), c.fill()), W, H)[..., 3]
    hole = shape(lambda c: rr(c, ox, oy, ow, oh, 44)); body = shape(lambda c: rr(c, left, oy-102, W-2*left, H-(oy-102)-28, 96)) * (1-hole); top = oy-102
    def bevel(m, wide, soft): # light from the upper left
        d = np.minimum(edt(m > .5), wide) / wide; g = gf(np.sin(d*math.pi/2), soft); gy, gx = np.gradient(g); return np.clip((gx*.6+gy*.8)*wide*.5, -1, 1)
    y, x = np.mgrid[0:H, 0:W]
    def grain(v): # v: along the sides, else along the top and bottom
        n = gf(rng.standard_normal((H, W)), (60, 3) if v else (3, 60)); f = gf(rng.standard_normal((H, W)), (22, .8) if v else (.8, 22)); return n/n.std()*.5 + f/f.std()*.5
    g = np.where((x < ox-6) | (x > ox+ow+6), grain(1), grain(0)); big = gf(rng.standard_normal((H, W)), 90)
    wood = np.clip(np.array([.36, .21, .115]) * (1+.20*g[..., None]) * (1+9*big[..., None]), 0, 1); wood *= 1+.55*bevel(body, 26, 3)[..., None]
    d = edt(hole < .5); wood *= 1-.62*np.exp(-((d-26.5)/4.5)**2)[..., None]; wood += np.exp(-((d-20.5)/3)**2)[..., None]*np.array([.16, .10, .05]); wood *= 1-.75*(np.exp(-(d/7)**2)*(1-hole))[..., None]
    iron = np.zeros((H, W)); b = H-28-(oy+oh) # as high at the bottom as the wood is there
    for sx in (0, 1):
        for sy in (0, 1):
            def f(c):
                c.save(); c.translate(W if sx else 0, H-28+top if sy else 0); c.scale(-1 if sx else 1, -1 if sy else 1); X = lambda v: left+(v-104)*k; Y = lambda v: v-28+top
                c.move_to(X(90), Y(10)); c.line_to(X(400), Y(10)); c.curve_to(X(360), Y(60), X(330), Y(70), X(322), Y(118)); c.line_to(X(228), Y(118)); c.line_to(X(206), Y(150)); c.line_to(X(206), Y(330)); c.curve_to(X(160), Y(350), X(130), Y(370), X(90), Y(420)); c.close_path(); c.restore()
            iron = np.maximum(iron, shape(f))
    iron *= body; n1 = gf(rng.standard_normal((H, W)), 1.6); n2 = gf(rng.standard_normal((H, W)), 14)
    metal = np.array([.235, .25, .28]) * (1+.07*n1/n1.std()+.12*n2/n2.std())[..., None] * (1+.95*bevel(iron, 14, 2)[..., None])
    wood *= 1-.55*(np.roll(gf(iron, 9), (8, 5), (0, 1))*(1-iron))[..., None]; art = wood*(1-iron[..., None]) + metal*iron[..., None]
    def knob(cx, cy, r, col, dark, soft):
        nonlocal art
        q = np.hypot(x-cx, y-cy); a = np.clip(r-q+.5, 0, 1)[..., None]; art = art*(1-(dark*np.exp(-((q-r-2)/soft)**2)*(q >= r))[..., None]); art = art*(1-a)+np.clip(np.array(col)*(1-.55*((x-cx)*.5+(y-cy)*.75)/r)[..., None], 0, 1)*a
    for px, py in ((150, 300), (168, 92), (300, 74)):
        for cx in (left+(px-104)*k, W-left-(px-104)*k):
            for cy in (py-28+top, H-28+top-(py-28+top)): knob(cx, cy, 17, (.42, .44, .48), .6, 4)
    G = [[(0,0,0,2),(0,.5,1,0),(0,1.2,1,.7)], [(0,2,.5,0),(.5,0,1,2),(.2,1.2,.8,1.2)], [(0,0,0,2),(1,0,1,2),(0,.7,1,1.3)], [(.5,0,.5,2),(0,.6,.5,0),(1,.6,.5,0)], [(0,0,1,1),(1,1,0,2),(0,0,0,2)], [(0,0,1,2),(1,0,0,2),(0,1,1,1)]] # strokes of our own
    def runes(c):
        c.set_line_width(7); c.set_line_cap(ca.LINE_CAP_ROUND); c.set_line_join(ca.LINE_JOIN_ROUND); c.set_source_rgb(1, 1, 1)
        for n in range(runes_[2]):
            for sx in (0, 1):
                cx = left+side_/2 if not sx else W-left-side_/2; cy = runes_[0]+n*runes_[1]
                for a in G[(n*2+sx*3) % 6]: c.move_to(cx-16+32*a[0], cy-26+26*a[1]); c.line_to(cx-16+32*a[2], cy-26+26*a[3]); c.stroke()
    m = surf(runes, W, H)[..., 3]; glow = gf(m, 13)*2.2+gf(m, 34)*2.6; art = art*(1-.5*m[..., None]) + np.clip(glow, 0, 1)[..., None]*np.array([.10, .50, .62])*body[..., None] + m[..., None]*np.array([.62, .95, 1.0])
    knob(W/2, stud, 34, (.78, .57, .26), .55, 5) # a brass stud: the home button
    im = Image.fromarray((np.dstack([np.clip(art, 0, 1), body])*255).round().astype(np.uint8), "RGBA"); im.save(f"/tmp/{name}.png"); im.resize((1024, 1024), Image.LANCZOS).save(f"{TO}/{name}.tga")
    Image.fromarray(np.dstack([np.full((H, W, 3), 255, np.uint8), (hole*255).astype(np.uint8)]), "RGBA").crop((ox, oy, ox+ow, oy+oh)).resize((256, 256), Image.LANCZOS).save(f"{TO}/{name}_mask.tga")
def forest(w=1024, h=2160): # a forest at night, in five rows with mist between them
    def draw(c):
        g = ca.LinearGradient(0, 0, 0, h); [g.add_color_stop_rgb(t, *q) for t, q in ((0, (.03,.07,.12)), (.45, (.09,.24,.29)), (.75, (.14,.33,.34)), (1, (.03,.08,.09)))]; c.set_source(g); c.paint()
        g = ca.RadialGradient(872, 300, 0, 872, 300, 860); g.add_color_stop_rgba(0, .85,.97,.92,.75); g.add_color_stop_rgba(.12, .75,.95,.9,.42); g.add_color_stop_rgba(1, .5,.8,.8,0); c.set_source(g); c.paint()
        c.set_source_rgb(.93, .98, .94); c.arc(872, 300, 54, 0, 7); c.fill()
        for k in range(5):
            y0 = 980+k*190; q = k/4; ground = lambda v: y0+60*math.sin(v/170+k*2); c.set_source_rgb(.17-.14*q, .36-.29*q, .37-.29*q); r = random.Random(20+k); xx = -60
            while xx < w+60:
                hh = r.uniform(230, 430)*(1+.35*q); yb = ground(xx); wd = hh*.20
                for j in range(7): yy = yb-hh*.13*j; ww = wd*(1-.125*j); c.move_to(xx, yy-hh*.26); c.line_to(xx+ww, yy); c.line_to(xx-ww, yy); c.close_path(); c.fill()
                xx += r.uniform(46, 92)*(1+.4*q)
            c.move_to(-10, h+10); [c.line_to(v, ground(v)-34-22*q) for v in range(-10, w+20, 10)]; c.line_to(w+10, h+10); c.close_path(); c.fill() # the ground goes along with the trees, so nothing shines through at their feet
            g = ca.LinearGradient(0, y0-90, 0, y0+170); g.add_color_stop_rgba(0, .6,.85,.82,0); g.add_color_stop_rgba(.6, .6,.85,.82,.26*(1-q)); g.add_color_stop_rgba(1, .6,.85,.82,0); c.set_source(g); c.rectangle(0, y0-90, w, 260); c.fill()
    f = surf(draw, w, h)[..., :3]; f = f+np.random.default_rng(4).normal(0, .006, (h, w, 1))
    Image.fromarray((np.clip(f, 0, 1)*255).round().astype(np.uint8)).resize((1024, 2048), Image.LANCZOS).save(f"{TO}/forest.tga")
if __name__ == "__main__":
    os.makedirs(TO, exist_ok=True)
    oak("oak", 1024, 1536, (218, 130, 588, 1240), 104, (480, 96, 7), 1440)
    oak("oak_wide", 1024, 1280, (122, 118, 780, 1040), 14, (452, 92, 5), 1206)
    forest()
