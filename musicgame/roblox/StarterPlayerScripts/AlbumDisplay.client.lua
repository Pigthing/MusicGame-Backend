-- StarterPlayerScripts/AlbumDisplay.client.lua
--
-- Purely presentational: listens for album data pushed by the server
-- and updates the UI. Never fetches from the backend itself.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local albumDisplayEvent = ReplicatedStorage:WaitForChild("AlbumDisplayEvent")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

-- Expects a ScreenGui named "AlbumUI" with a Frame containing:
--   AlbumTitle  (TextLabel)
--   AlbumArtist (TextLabel)
--   AlbumCover  (ImageLabel)
--   AlbumRarity (TextLabel)
local function updateDisplay(album)
	local screenGui = playerGui:FindFirstChild("AlbumUI")
	if not screenGui then
		warn("[AlbumDisplay] AlbumUI ScreenGui not found in PlayerGui")
		return
	end

	local frame = screenGui:FindFirstChild("Frame")
	if not frame then
		return
	end

	local titleLabel = frame:FindFirstChild("AlbumTitle")
	local artistLabel = frame:FindFirstChild("AlbumArtist")
	local coverImage = frame:FindFirstChild("AlbumCover")
	local rarityLabel = frame:FindFirstChild("AlbumRarity")

	if titleLabel then
		titleLabel.Text = album.title
	end
	if artistLabel then
		artistLabel.Text = album.artist
	end
	if coverImage and album.cover_url then
		coverImage.Image = album.cover_url
	end
	if rarityLabel then
		rarityLabel.Text = album.rarity or "Common"
	end
end

albumDisplayEvent.OnClientEvent:Connect(updateDisplay)
