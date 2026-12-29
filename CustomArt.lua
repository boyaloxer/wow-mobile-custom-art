-- Custom Art: the player's own pictures on the phone and around it. The game can only show pictures that are in its folder in a form it
-- knows, so the Charging Dock puts them there (the addon WoWMobile_ArtData). This app chooses among them and places the frame's buttons.
local UI = WoWMobile.UI
local app = WoWMobile:RegisterApp({ id = "customart", name = "Custom Art", icon = "Interface\\AddOns\\WoWMobile_CustomArt\\icon", mark = "Interface\\AddOns\\WoWMobile_CustomArt\\mark", marks = true, color = { .49, .184, .271 }, version = "0.8", author = "WoW Mobile", tablet = true,
	onClose = function() WoWMobile:ShowButtonHandles(false) WoWMobile:HighlightFrame(false) end })
app:SetTabs({ { screen = "main", label = "Background", glyph = "image" }, { screen = "frame", label = "Frame", glyph = "phone" }, { screen = "buttons", label = "Buttons", glyph = "circle" }, { screen = "font", label = "Font", glyph = "text" } })

-- The fonts. tools/make_fonts.py gave each the same measure, so any of them fits everywhere on the phone.
for _, f in ipairs({ { "rounded", "Rounded" }, { "book", "Book" }, { "tale", "Tale" }, { "gothic", "Gothic", false }, { "comic", "Comic", false }, { "hand", "Handwriting" }, { "pixel", "Terminal", false }, { "mono", "Typewriter", false }, { "clear", "Easy to read", false } }) do
	local at = "Interface\\AddOns\\WoWMobile_CustomArt\\Fonts\\" .. f[1]
	WoWMobile:RegisterFont({ id = f[1], name = f[2], regular = at .. "-Regular.ttf", medium = at .. "-Medium.ttf", bold = at .. "-Bold.ttf", cyrillic = f[3] })
end
WoWMobile:RegisterFont({ id = "wow", name = "World of Warcraft", regular = "Fonts\\FRIZQT__.TTF", cyrillic = false, fit = true }) -- the game's own, as it comes

-- what the dock brought
do
	local load = C_AddOns and C_AddOns.LoadAddOn or LoadAddOn
	if load then pcall(load, "WoWMobile_ArtData") end
	local D, AT = rawget(_G, "WoWMobile_ArtData"), "Interface\\AddOns\\WoWMobile_ArtData\\"
	if type(D) == "table" and D.v == 1 then
		for _, e in ipairs(D.walls or {}) do
			pcall(WoWMobile.RegisterWallpaper, WoWMobile, { id = "art-" .. e.id, name = e.name, file = AT .. e.file, width = e.w, height = e.h,
				glass = e.glass and AT .. e.glass or nil, page = e.page and AT .. e.page or nil, look = e.look }) -- (the Charging Dock 0.20 or newer)
		end
		for _, e in ipairs(D.fonts or {}) do -- measured by the dock
			local function file(n) return type(n) == "string" and AT .. n or nil end
			pcall(WoWMobile.RegisterFont, WoWMobile, { id = "art-" .. tostring(e.id), name = e.name, regular = file(e.regular), medium = file(e.medium), bold = file(e.bold), cyrillic = e.cyrillic })
		end
		for _, e in ipairs(D.frames or {}) do
			pcall(WoWMobile.RegisterModel, WoWMobile, { id = "art-" .. e.id, name = e.name, file = AT .. e.file, mask = e.mask and AT .. e.mask or nil, width = e.w, height = e.h, screen = e.screen, corner = e.corner })
		end
	end
end

local function howTo(s, what, thing)
	local W = s.body:GetWidth() - 32
	local f = CreateFrame("Frame", nil, s.body)
	UI.Box(f, 14, "surface")
	local head = UI.Text(f, "Add your own " .. what, { size = 15, weight = "bold", width = W - 32 })
	head:SetPoint("TOPLEFT", f, "TOPLEFT", 16, -14)
	local text = UI.Text(f, "1. Open the Charging Dock on your computer.\n2. Choose Custom Art, then add " .. (thing or "a picture") .. ".\n3. Restart the game. It only finds new files when it starts.", { size = 13, color = "sub", width = W - 32, lines = 9 })
	text:SetPoint("TOPLEFT", head, "BOTTOMLEFT", 0, -8)
	f:SetSize(W, 48 + text:GetStringHeight() + 16)
	return s:Add(f, 14)
end
-- pictures side by side. list() -> { { id, name, paint(texture, w, h) }, ... }
local function grid(s, w, h, list, chosen, choose)
	local W = s.body:GetWidth() - 32
	local across = math.floor((W + 10) / (w + 10))
	local gap = across > 1 and math.min(16, (W - across * w) / (across - 1)) or 0
	local f, tiles = CreateFrame("Frame", nil, s.body), {}
	f:SetSize(W, 1)
	function f:Draw()
		local l, on = list(), chosen()
		for i = 1, math.max(#l, #tiles) do
			local e, t = l[i], tiles[i]
			if e and not t then
				t = CreateFrame("Button", nil, f)
				t:SetSize(w, h + 24)
				t:SetPoint("TOPLEFT", f, "TOPLEFT", (i - 1) % across * (w + gap), -math.floor((i - 1) / across) * (h + 36))
				local back = CreateFrame("Frame", nil, t)
				back:SetPoint("TOPLEFT") back:SetPoint("TOPRIGHT") back:SetHeight(h)
				UI.Box(back, 12, "surface")
				t.ring = CreateFrame("Frame", nil, t)
				t.ring:SetPoint("TOPLEFT", -3, 3) t.ring:SetPoint("TOPRIGHT", 3, 3) t.ring:SetHeight(h + 6)
				t.ring:SetFrameLevel(math.max(0, t:GetFrameLevel() - 1))
				UI.Ring(t.ring, 14)
				t.pic = back:CreateTexture(nil, "ARTWORK")
				t.pic:SetPoint("CENTER")
				t.name = UI.Text(t, "", { size = 12, justify = "CENTER", width = w })
				t.name:SetPoint("BOTTOM", t, "BOTTOM", 0, 2)
				t:RegisterForClicks("LeftButtonUp")
				t:SetScript("OnClick", function() app:PlaySound("tap") choose(t.e.id) end)
				tiles[i] = t
			end
			t:SetShown(e ~= nil)
			if e then
				t.e = e
				e.paint(t.pic, w - 6, h - 6)
				t.name:SetText(e.name)
				UI.Paint(t.name, "SetTextColor", e.id == on and "text" or "sub")
				t.ring:SetShown(e.id == on)
			end
		end
		self:SetHeight(math.max(1, math.ceil(#l / across) * (h + 36) - 12))
	end
	return s:Add(f, 16)
end

---------------------------------------------------------------------------
-- Behind the screen
---------------------------------------------------------------------------
app:AddScreen("main", { title = "Custom Art", build = function(body)
	local s = UI.Scroll(body)
	local W = body:GetWidth() - 32
	local where = "home"
	s:Add(UI.Segment(s.body, { width = W, options = { { "home", "Home screen" }, { "lock", "Lock screen" } }, get = function() return where end, set = function(v) where = v body.Draw() end }), 4)
	local function used() local l = WoWMobile:GetLook() if where == "home" then return l.wallpaper end return l.lockWallpaper or false end
	local function paint(id) return function(t, w, h) t:SetSize(w, h) WoWMobile:PaintWallpaper(t, id, w, h) end end
	local pics = grid(s, 74, 150, function()
		local l = {}
		if where == "lock" then l[1] = { id = false, name = "Same", paint = paint(WoWMobile:GetLook().wallpaper) } end
		for own = 1, 2 do for _, e in ipairs(WoWMobile:GetWallpapers()) do if e.own == (own == 1) then l[#l + 1] = { id = e.id, name = e.name, paint = paint(e.id) } end end end
		return l
	end, used, function(id)
		if where == "home" then WoWMobile:SetLook({ wallpaper = id }) else WoWMobile:SetLook({ lockWallpaper = id }) end
		body.Draw()
	end)
	-- how it lies
	local part = {}
	local function now() return used() or WoWMobile:GetLook().wallpaper end
	for _, e in ipairs({ { "zoom", "Zoom", 1, 3 }, { "x", "Left and right", 0, 1 }, { "y", "Up and down", 0, 1 }, { "dim", "Darker", 0, .8 } }) do
		local h = s:Heading(e[2])
		local sl = s:Add(UI.Slider(s.body, { min = e[3], max = e[4], width = W - 8, get = function() return WoWMobile:GetPicture(now())[e[1]] end, set = function(v) WoWMobile:SetPicture(now(), { [e[1]] = v }) end }), 4, 20)
		part[#part + 1] = { h, sl }
	end
	local reset = s:Add(UI.Button(s.body, { text = "As it was", style = "soft", onClick = function()
		local own = now():find("^art%-")
		WoWMobile:SetPicture(now(), { x = .5, y = own and .5 or .6, zoom = 1, dim = 0 })
		body.Draw()
	end }), 16)
	local lock = s:Paragraph("The lock screen is off. You can turn it on in Settings.")
	howTo(s, "picture")
	function body.Draw()
		pics:Draw()
		local same = used() == false
		for _, p in ipairs(part) do p[1]:SetShown(not same) p[2]:SetShown(not same) p[2]:Refresh() end
		reset:SetShown(not same)
		lock:SetShown(where == "lock" and WoWMobile.HasLockScreen and not WoWMobile:HasLockScreen() or false)
		s:Layout()
	end
end, onShow = function(body) body.Draw() end })

---------------------------------------------------------------------------
-- Around it
---------------------------------------------------------------------------
-- The one in use is marked in the list, and lights up around the page.
app:AddScreen("frame", { title = "Frame", build = function(body)
	local s = UI.Scroll(body)
	local function pictures(which)
		return function()
			local l = {}
			for _, m in ipairs(WoWMobile:GetModels()) do
				if m.own == which then
					l[#l + 1] = { id = m.id, name = m.name, paint = function(t, w, h)
						local k = math.min(w, h * m.ratio)
						t:SetSize(k, k / m.ratio)
						t:SetTexture(m.file)
					end }
				end
			end
			return l
		end
	end
	local function now() return WoWMobile:GetLook().model end
	local function choose(id)
		WoWMobile:SetLook({ model = id })
		body.Draw()
		WoWMobile:HighlightFrame()
	end
	local head = s:Heading("Yours")
	local own = grid(s, 102, 150, pictures(true), now, choose)
	local tip = s:Paragraph("Does your frame have buttons in its art? Under Buttons you can lay invisible ones over them, so they work.")
	s:Heading("Built in")
	local built = grid(s, 102, 150, pictures(false), now, choose)
	howTo(s, "frame")
	s:Paragraph("Best is a PNG with a see-through hole for the screen. The hole can have any shape. With another picture you draw the screen's place yourself in the Charging Dock.")
	function body.Draw()
		local any = #pictures(true)() > 0
		for _, x in ipairs({ head, own, tip }) do x:SetShown(any) end
		own:Draw()
		built:Draw()
		s:Layout()
	end
end, onShow = function(body) body.Draw() WoWMobile:HighlightFrame() end, onHide = function() WoWMobile:HighlightFrame(false) end })

---------------------------------------------------------------------------
-- The two buttons on the frame
---------------------------------------------------------------------------
app:AddScreen("buttons", { title = "Buttons", build = function(body)
	local s = UI.Scroll(body)
	local W = body:GetWidth() - 32
	s:Paragraph("Drag the marked buttons on the frame to where you want them. Every frame remembers its own.")
	body.all = {}
	for _, b in ipairs({ { "side", "Side button", "Puts your phone away." }, { "home", "Home button", "Goes home, like the bar at the bottom of the screen. The bar comes back when this is off." } }) do
		s:Heading(b[2])
		local look = s:Add(UI.Segment(s.body, { width = W, options = { { "drawn", "Shown" }, { "clear", "Invisible" }, { "off", "Off" } }, get = function() return WoWMobile:GetButtons()[b[1]].look end, set = function(v) WoWMobile:SetButton(b[1], { look = v }) body.Draw() end }), 6)
		s:Paragraph(b[3])
		local size = s:Add(UI.Slider(s.body, { min = .5, max = 2.5, width = W - 8, get = function() return WoWMobile:GetButtons()[b[1]].size end, set = function(v) WoWMobile:SetButton(b[1], { size = v }) end }), 8, 20)
		body.all[#body.all + 1] = { b[1], look, size }
	end
	s:Add(UI.Button(s.body, { text = "Put them back", style = "soft", onClick = function() WoWMobile:SetButton("side") WoWMobile:SetButton("home") body.Draw() end }), 20)
	s:Paragraph("Invisible buttons still work. Use them over buttons that are part of your art.")
	function body.Draw()
		local now = WoWMobile:GetButtons()
		for _, e in ipairs(body.all) do e[2]:Refresh() e[3]:Refresh() e[3]:SetShown(now[e[1]].look ~= "off") end
		s:Layout()
	end
end, onShow = function(body) body.Draw() WoWMobile:ShowButtonHandles(true) end, onHide = function() WoWMobile:ShowButtonHandles(false) end })

---------------------------------------------------------------------------
-- The letters on every page
---------------------------------------------------------------------------
app:AddScreen("font", { title = "Font", build = function(body)
	local s = UI.Scroll(body)
	local W = body:GetWidth() - 32
	local rows = {}
	s:Paragraph("For the whole phone and every app on it. Each one is sized so that everything still fits.")
	local fonts = {}
	for own = 1, 2 do for _, f in ipairs(WoWMobile:GetFonts()) do if (f.id:find("^art%-") ~= nil) == (own == 1) then fonts[#fonts + 1] = f end end end -- the player's own first
	for _, f in ipairs(fonts) do
		local b = CreateFrame("Button", nil, s.body)
		b:SetSize(W, 66)
		b.ring = CreateFrame("Frame", nil, b)
		b.ring:SetPoint("TOPLEFT", -2, 2) b.ring:SetPoint("BOTTOMRIGHT", 2, -2)
		b.ring:SetFrameLevel(math.max(0, b:GetFrameLevel() - 1))
		UI.Ring(b.ring, 16)
		UI.Box(b, 14, "surface")
		local name = UI.Text(b, f.name, { size = 17, weight = "bold", width = W - 70 })
		WoWMobile:PaintFont(name, f.id, 17, "bold")
		name:SetPoint("TOPLEFT", b, "TOPLEFT", 16, -12)
		local line = UI.Text(b, "", { size = 13, color = "sub", width = W - 32 })
		WoWMobile:PaintFont(line, f.id, 13)
		line:SetText("Black Lotus, 160g 71s, up 13.0% today")
		line:SetPoint("BOTTOMLEFT", b, "BOTTOMLEFT", 16, 13)
		b.check = UI.Glyph(b, "check", 18, "accent")
		b.check:SetPoint("TOPRIGHT", b, "TOPRIGHT", -14, -12)
		b:RegisterForClicks("LeftButtonUp")
		b:SetScript("OnClick", function() app:PlaySound("tap") WoWMobile:SetLook({ font = f.id }) if app:IsOpen() then body.Draw() end end)
		b.id = f.id
		rows[#rows + 1] = s:Add(b, 10)
	end
	if #rows < 2 then s:Paragraph("These fonts don't have the letters of your game's language, so the phone uses the game's own.") end
	howTo(s, "font", "a .ttf file")
	function body.Draw()
		local on = WoWMobile:GetLook().font
		for _, b in ipairs(rows) do b.ring:SetShown(b.id == on) b.check:SetShown(b.id == on) end
	end
	body.rows = rows
end, onShow = function(body) body.Draw() end })
