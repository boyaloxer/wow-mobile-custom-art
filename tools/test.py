# Copyright (C) 2026 boyaloxer
# SPDX-License-Identifier: GPL-2.0-only
"""Checks of Custom Art, in the phone's simulated WoW. python3 tools/test.py
It needs the phone's repository (wow-mobile) beside this one, or its place in WOWMOBILE."""
import os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PHONE = os.environ.get("WOWMOBILE") or os.path.join(ROOT, "..", "wow-mobile")
sys.path.insert(0, os.path.join(PHONE, "tools", "sim"))
import sim
from sim import Sim
sim.PLACES.update({"WoWMobile_CustomArt": ROOT, "WoWMobile_ArtData": tempfile.mkdtemp()}); done = 0
def shot(s, n): # python3 tools/test.py a-folder: pictures too
    if len(sys.argv) > 1: s.shot(n, sys.argv[1])
def check(s, what, code=None):
    global done
    if code is not None: assert s.lua.eval(code), f"FAILED: {what}   ({code})\n" + "\n".join(s.errors())
    assert not s.errors(), f"FAILED: {what}: Lua errors\n" + "\n".join(s.errors())
    done += 1; print("ok  ", what)
AD = ("WoWMobile", "WoWMobile_CustomArt"); ON = "WoWMobileDB={phone={welcomed=true,logins=9}} "
DATA = "WoWMobile_ArtData={v=1,walls={{id='a1',name='Glow',file='w1',w=1600,h=900,glass='w1g',page='w1p',look={ink={1,1,1},head={1,1,1},acc={.2,.9,.4},on={0,0,0},hi={.5,1,.6},mark={.5,1,.6},cover={0,0,0},back={.1,.1,.1},shade=.3}},{id='bad one!',file=3}},frames={{id='b1',name='Bark',file='f1',mask='f1m',w=1000,h=1500,screen={240,220,760,1200},corner=70},{id='b2',name='Broken',file='f2',w=10,h=10,screen={}}}} "
s = Sim(saved=ON, addons=AD); s.do("P.Phone.OpenApp('customart') SIM.go(1) L=function() return WoWMobile:GetLook() end")
check(s, "with nothing added it says how", "SIM.find('Add your own picture')"); s.do("SIM.press('Frame') SIM.go(.5)"); check(s, "also for frames", "SIM.find('Add your own frame') and SIM.find('Halo') and SIM.find('Folio')"); check(s, "the frame in use lights up", "P.Phone.parts.glows.halo:IsShown()"); s.do("SIM.go(3)"); check(s, "for a moment", "not P.Phone.parts.glows.halo:IsShown()")
s.do("SIM.press('Slate') SIM.go(.4)"); check(s, "a built-in one can be picked here, and lights up instead", "WoWMobile:GetLook().model=='slate' and P.Phone.parts.glows.slate:IsShown() and not P.Phone.parts.glows.halo:IsShown()")
s.do("P.Set('reduceMotion',true) SIM.press('Tank') SIM.go(.4)"); check(s, "also without animations", "P.Phone.parts.glows.tank:IsShown()"); s.do("SIM.go(3) P.Set('reduceMotion',false)"); check(s, "and it goes again", "not P.Phone.parts.glows.tank:IsShown()")
s.do("SIM.press('Buttons') SIM.go(.5)"); check(s, "buttons of a built-in phone can be moved too", "P.Phone.parts.handles.side:IsShown() and not P.Phone.parts.handles.home:IsShown()")
s = Sim(saved=ON, addons=AD); s.do("P.Phone.OpenApp('customart') SIM.go(1) L=function() return WoWMobile:GetLook() end"); s.do("SIM.press('Forest') SIM.go(.5)"); check(s, "a forest comes with it, with glass in its colors", "L().wallpaper=='forest' and not P.WallLook().plain")
s.do("SIM.press('Frame') SIM.go(.5)"); check(s, "what comes with it isn't listed as yours", "not SIM.find('Yours')"); s.do("SIM.press('Runed oak') SIM.go(1.5)"); check(s, "and a frame of oak and iron", "L().model=='oak' and P.W==360")
s.do("P.Phone.GoHome(true) SIM.go(1.5)"); shot(s, "20-oak"); s.do("P.Phone.OpenApp('customart') SIM.go(1)"); check(s, "its brass stud is the home button, right where it is painted", "(function() local b=P.Phone.parts.button local sh=P.Phone.parts.shell local x=(b:GetLeft()+b:GetRight())/2-sh:GetLeft() local y=sh:GetTop()-(b:GetTop()+b:GetBottom())/2 return b:IsShown() and math.abs(x/sh:GetWidth()-.5)<.01 and math.abs(y/sh:GetHeight()-1440/1536)<.005 and WoWMobile:GetButtons().home.look=='clear' end)()")
s.do("SIM.click(P.Phone.parts.button) SIM.go(1)"); check(s, "a click on it goes home", "not P.Phone.current")
s.do("P.Phone.OpenApp('customart','frame') SIM.go(1)"); shot(s, "21-frames"); s.do("SIM.press('Oak tablet') SIM.go(1.5)"); check(s, "the same as a tablet", "L().model=='oak-wide' and P.W==570"); s.do("P.Phone.GoHome(true) SIM.go(1.5)"); shot(s, "22-oak-tablet"); s.do("P.Phone.OpenApp('customart') SIM.go(1)"); shot(s, "23-app")
s = Sim(saved=ON, addons=AD); s.do("WoWMobile:SetLook({model='classic'}) P.Phone.OpenApp('customart') SIM.go(1) SIM.press('Buttons') SIM.go(.5) H=P.Phone.parts.handles"); check(s, "the buttons light up like the frame does", "H.side.glow:IsVisible() and H.home.glow:IsVisible() and math.abs(H.home.glow:GetAlpha()-.6)<.01 and H.home.glow:GetWidth()==P.Phone.parts.button:GetWidth()"); shot(s, "30-buttons")
s.do("SIM.go(2.2)"); check(s, "and it goes away by itself, while the page is still open", "not H.side.glow:IsShown() and not H.home.glow:IsShown() and H.home:IsShown()"); shot(s, "31-after")
s.do("SIM.run(H.home,'OnEnter') SIM.go(4)"); check(s, "the one under the pointer is lit as long as it's there", "H.home.glow:IsVisible() and not H.side.glow:IsShown()"); s.do("SIM.run(H.home,'OnLeave') SIM.go(2.2)"); check(s, "and then not", "not H.home.glow:IsShown()")
s.do("WoWMobile:SetButton('home',{size=1.2}) SIM.go(.3)"); check(s, "a change shows which one it is", "H.home.glow:IsVisible() and not H.side.glow:IsShown()"); s.do("SIM.go(2.2)"); check(s, "for a moment", "not H.home.glow:IsShown()")
s.do("WoWMobile:SetButton('home') SIM.press('Frame') SIM.go(.4)"); check(s, "on another page none of them", "not H.side.glow:IsVisible() and not H.home.glow:IsVisible()"); s.do("P.Set('reduceMotion',true) SIM.press('Buttons') SIM.go(.4)"); check(s, "also without animations", "H.home.glow:IsVisible()"); s.do("SIM.go(2)"); check(s, "it ends", "not H.home.glow:IsShown()")
s = Sim(saved=ON + DATA, addons=AD); s.do("P.Phone.OpenApp('customart') SIM.go(1) L=function() return WoWMobile:GetLook() end"); check(s, "the player's pictures come first, broken ones are left out", "WoWMobile:GetWallpapers()[14].id=='art-a1' and #WoWMobile:GetWallpapers()==14 and SIM.find('Glow')")
s.do("SIM.press('Glow') SIM.go(.2)"); check(s, "one click and it is behind the home screen", "L().wallpaper=='art-a1' and L().lockWallpaper==nil"); check(s, "and the glass takes its colors", "not P.WallLook().plain and P.WallLook().acc[2]==.9")
s.do("SIM.press('Lock screen') SIM.go(.2)"); check(s, "the lock screen may have its own, and says when it is off", "SIM.find('Same') and SIM.find('The lock screen is off. You can turn it on in Settings.')"); s.do("SIM.press('Tide') SIM.go(.2)"); check(s, "another there", "L().lockWallpaper=='tide' and L().wallpaper=='art-a1'"); s.do("SIM.press('Same') SIM.go(.2)"); check(s, "and the same again", "L().lockWallpaper==nil")
s.do("P.Set('model','slate') SIM.go(.5) SIM.press('Frame') SIM.go(.5) SIM.press('Bark') SIM.go(1.5)"); check(s, "a frame, and the page is still open", "L().model=='art-b1' and P.apps.customart:CurrentScreen()=='frame' and P.Phone.parts.glows['art-b1']:IsShown()")
s.do("SIM.press('Buttons') SIM.go(.5) SIM.press('Invisible') SIM.go(.2)"); check(s, "its buttons can be turned on, with a handle", "P.Phone.parts.handles.on and (WoWMobile:GetButtons().side.look=='clear' or WoWMobile:GetButtons().home.look=='clear')")
s.do("WoWMobile:SetButton('home',{look='drawn'}) local h=P.Phone.parts.handles.home local l,b,r,t=h:Rect() y0=WoWMobile:GetButtons().home.y SIM.cursor={(l+r)/2,(b+t)/2} SIM.down=true SIM.run(h,'OnMouseDown','LeftButton') SIM.go(.1) SIM.cursor={(l+r)/2+20,(b+t)/2+20} SIM.go(.1) SIM.down=false SIM.go(.1)"); check(s, "and dragged", "WoWMobile:GetButtons().home.y<y0-.01 and WoWMobile:GetButtons().home.x>.5")
s.do("SIM.press('Put them back') SIM.go(.2)"); check(s, "and put back", "WoWMobile:GetButtons().home.look=='off'"); s.do("WoWMobile:SetButton('side',{look='drawn'}) P.Phone.GoHome() SIM.go(1)"); check(s, "the handles go with the page", "not P.Phone.parts.handles.side:IsShown()")
s.do("P.Phone.OpenApp('customart','frame') SIM.go(1) SIM.press('Slate') SIM.go(1.5)"); check(s, "back to a built-in one", "L().model=='slate'")
s.do("SIM.press('Font') SIM.go(.5)"); check(s, "every font can be read here in its own letters", "#P.apps.customart.screens.font.body.rows==11")
# the game reads a font in the background: a text written before it has it stays empty until it is written again
s = Sim(saved=ON, addons=AD); LATE = """local I=getmetatable(CreateFrame('Frame'):CreateFontString()).__index local font,text=I.SetFont,I.SetText READ={} WROTE={}
I.SetFont=function(f,file,...) READ[file]=READ[file] or SIM.t+.6 return font(f,file,...) end I.SetText=function(f,t) if t and t~='' then WROTE[f]=SIM.t>=(READ[f:GetFont()] or 0) end return text(f,t) end
function EMPTY() local n=0 for _,f in ipairs(SIM.all) do if f:IsVisible() then for _,r in ipairs(f.regions) do if r.kind=='FontString' and (r.text or '')~='' and WROTE[r]==false then n=n+1 end end end end return n end """
s.do(LATE + "P.Phone.Show(true) SIM.go(4) P.Phone.OpenApp('customart') SIM.go(1) SIM.press('Font') SIM.go(.05)"); check(s, "fonts still being read: their samples are empty", "EMPTY()>5"); s.do("SIM.go(2)"); check(s, "and are there as soon as they can be, without a click", "EMPTY()==0")
s.do("READ={} SIM.press('Tale') SIM.go(.05)"); check(s, "another font for the whole phone", "EMPTY()>5"); s.do("SIM.go(2)"); check(s, "nothing stays empty", "EMPTY()==0")
s.do("SIM.press('Tale') SIM.go(1.5)"); check(s, "one click and the whole phone has it, on the same page", "WoWMobile:GetLook().font=='tale' and P.apps.customart:CurrentScreen()=='font' and P.Phone.parts.clock:GetFont():find('tale%-Bold') and P.Phone.IsShown()")
s.do("GetLocale=function() return 'ruRU' end"); check(s, "in Russian only those with its letters", "#WoWMobile:GetFonts()==5 and P.FontWorks('tale') and not P.FontWorks('gothic')"); s.do("GetLocale=function() return 'koKR' end"); check(s, "in Korean none of them", "#WoWMobile:GetFonts()==0 and WoWMobile:GetLook().font=='inter'"); s.do("GetLocale=function() return 'enUS' end")
s = Sim(saved="WoWMobileDB={phone={welcomed=true,logins=9,font='tale'}} ", addons=("WoWMobile",)); s.do("P.Phone.Show(true) SIM.go(1)"); check(s, "without this app the phone has its own again", "P.Phone.parts.clock:GetFont():find('Inter')")
s = Sim(saved=ON + "WoWMobile_ArtData={v=1,walls={},frames={},fonts={{id='f1',name='Mine',regular='x-1-regular.ttf',cyrillic=true},{id='f2'}}} ", addons=AD); s.lua.execute("for _,f in pairs(P.fonts['art-f1'].files) do assert(f:find('ArtData')) end")
check(s, "a font of the player's own is offered, a broken entry isn't", "P.fonts['art-f1'].name=='Mine' and P.fonts['art-f2']==nil and #WoWMobile:GetFonts()==12")
print(done, "checks passed")
