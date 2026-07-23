-- ServerScriptService/AlbumFetcher.server.lua
--
-- Fetches album data from the backend and broadcasts it to clients.
-- Runs SERVER-SIDE ONLY. Never let clients call the backend directly --
-- that would let exploiters spoof album data, fake purchases, etc.
-- (This is the security pattern Phase 4 builds out fully.)

local HttpService = game:GetService("HttpService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- Replace with your deployed backend URL once you deploy it (see README).
-- Roblox live servers CANNOT reach "localhost" -- only a public URL.
local BACKEND_URL = "https://your-deployed-backend.example.com"

local albumDisplayEvent = ReplicatedStorage:WaitForChild("AlbumDisplayEvent")

local function getAlbum(albumId: number)
	local success, result = pcall(function()
		return HttpService:GetAsync(BACKEND_URL .. "/albums/" .. tostring(albumId))
	end)

	if not success then
		warn("[AlbumFetcher] Request failed: " .. tostring(result))
		return nil
	end

	local decodeOk, album = pcall(function()
		return HttpService:JSONDecode(result)
	end)

	if not decodeOk then
		warn("[AlbumFetcher] JSON decode failed: " .. tostring(album))
		return nil
	end

	return album
end

-- Phase 1 test: fetch album id 1 and show it to everyone currently in the server.
local album = getAlbum(1)
if album then
	print(string.format("[AlbumFetcher] Loaded: %s by %s (%s)", album.title, album.artist, album.rarity))
	albumDisplayEvent:FireAllClients(album)
else
	warn("[AlbumFetcher] Could not load album 1 - check BACKEND_URL and that HttpService is enabled.")
end

-- Fire the current album to any player who joins after the initial fetch.
game.Players.PlayerAdded:Connect(function(player)
	if album then
		albumDisplayEvent:FireClient(player, album)
	end
end)
