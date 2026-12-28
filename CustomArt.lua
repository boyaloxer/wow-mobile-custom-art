-- Custom Art: the player's own pictures on the phone and around it. The game can only show pictures that are in its folder in a form it
-- knows, so the Charging Dock puts them there (the addon WoWMobile_ArtData). This app chooses among them and places the frame's buttons.
local UI = WoWMobile.UI
local app = WoWMobile:RegisterApp({ id = "customart", name = "Custom Art", icon = "Interface\\AddOns\\WoWMobile_CustomArt\\icon", color = { .49, .184, .271 }, version = "0.1", author = "WoW Mobile", tablet = true,
	onClose = function() WoWMobile:ShowButtonHandles(false) end })
app:SetTabs({ { screen = "main", label = "Background", glyph = "image" }, { screen = "frame", label = "Frame", glyph = "phone" }, { screen = "buttons", label = "Buttons", glyph = "circle" } })

-- what the dock brought
local mine = { walls = 0, frames = 0 }
do
	local load = C_AddOns and C_AddOns.LoadAddOn or LoadAddOn
	if load then pcall(load, "WoWMobile_ArtData") end
	local D, AT = rawget(_G, "WoWMobile_ArtData"), "Interface\\AddOns\\WoWMobile_ArtData\\"
	if type(D) == "table" and D.v == 1 then
		for _, e in ipairs(D.walls or {}) do
			if pcall(WoWMobile.RegisterWallpaper, WoWMobile, { id = "art-" .. e.id, name = e.name, file = AT .. e.file, width = e.w, height = e.h }) then mine.walls = mine.walls + 1 end
		end
		for _, e in ipairs(D.frames or {}) do
			if pcall(WoWMobile.RegisterModel, WoWMobile, { id = "art-" .. e.id, name = e.name, file = AT .. e.file, mask = e.mask and AT .. e.mask or nil, width = e.w, height = e.h, screen = e.screen, corner = e.corner }) then mine.frames = mine.frames + 1 end
		end
	end
end

local function howTo(s, what)
	local W = s.body:GetWidth() - 32
	local f = CreateFrame("Frame", nil, s.body)
	UI.Box(f, 14, "surface")
	local head = UI.Text(f, "Add your own " .. what, { size = 15, weight = "bold", width = W - 32 })
	head:SetPoint("TOPLEFT", f, "TOPLEFT", 16, -14)
	local text = UI.Text(f, "1. Open the Charging Dock on your computer.\n2. Choose Custom Art, then add a picture.\n3. Restart the game. It only finds new pictures when it starts.", { size = 13, color = "sub", width = W - 32, lines = 9 })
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
				UI.Box(t.ring, 14, "accent")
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
app:AddScreen("frame", { title = "Frame", build = function(body)
	local s = UI.Scroll(body)
	local function own() local l = {} for _, m in ipairs(WoWMobile:GetModels()) do if m.own then l[#l + 1] = m end end return l end
	local function isOwn(id) for _, m in ipairs(own()) do if m.id == id then return true end end return false end
	local frames = grid(s, 102, 150, function()
		local l = {}
		for i, m in ipairs(own()) do
			l[i] = { id = m.id, name = m.name, paint = function(t, w, h)
				local k = math.min(w, h * m.ratio)
				t:SetSize(k, k / m.ratio)
				t:SetTexture(m.file)
			end }
		end
		return l
	end, function() return WoWMobile:GetLook().model end, function(id)
		local was = WoWMobile:GetLook().model
		if not isOwn(was) then app.db.before = was end
		WoWMobile:SetLook({ model = id })
		body.Draw()
	end)
	local off = s:Add(UI.Button(s.body, { text = "Back to a built-in one", style = "soft", onClick = function()
		WoWMobile:SetLook({ model = app.db.before or "halo" })
		if app:IsOpen() then body.Draw() end
	end }), 16)
	local tip = s:Paragraph("Does your frame have buttons in its art? Under Buttons you can lay invisible ones over them, so they work.")
	howTo(s, "frame")
	s:Paragraph("Best is a PNG with a see-through hole for the screen. The hole can have any shape. With another picture you draw the screen's place yourself in the Charging Dock.")
	function body.Draw()
		local on = isOwn(WoWMobile:GetLook().model)
		frames:SetShown(#own() > 0)
		frames:Draw()
		off:SetShown(on)
		tip:SetShown(on)
		s:Layout()
	end
end, onShow = function(body) body.Draw() end })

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
