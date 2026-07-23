-- ServerScriptService/Bootstrap.server.lua
--
-- Creates the RemoteEvent that the rest of Phase 1 depends on, so you
-- don't have to manually create it in Studio. Safe regardless of script
-- execution order -- AlbumFetcher.server.lua uses WaitForChild, which
-- simply yields until this RemoteEvent exists.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

if not ReplicatedStorage:FindFirstChild("AlbumDisplayEvent") then
	local event = Instance.new("RemoteEvent")
	event.Name = "AlbumDisplayEvent"
	event.Parent = ReplicatedStorage
	print("[Bootstrap] Created AlbumDisplayEvent RemoteEvent")
end
