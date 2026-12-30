
import pygame
import json
from pathlib import Path


class TileMap:

    def __init__(self, map_path):

        # Load map
        map_path = Path(map_path).resolve()

        with open(map_path, "r") as file:
            self.data = json.load(file)

        self.tile_width = self.data["tilewidth"]
        self.tile_height = self.data["tileheight"]
        self.layers = self.data["layers"]

        # Load tilesets
        self.tilesets = []

        for data in self.data["tilesets"]:

            tileset = {
                "firstgid": data["firstgid"],
                "tilewidth": data["tilewidth"],
                "tileheight": data["tileheight"],
                "columns": data["columns"],
                "images": {}
            }

            # Regular tileset atlas
            if "image" in data:

                image_path = (map_path.parent / data["image"]).resolve()

                tileset["image"] = pygame.image.load(
                    str(image_path)
                ).convert_alpha()

            # Image collection
            else:

                for tile in data["tiles"]:

                    image_path = (map_path.parent / tile["image"]).resolve()

                    tileset["images"][tile["id"]] = pygame.image.load(
                        str(image_path)
                    ).convert_alpha()

            self.tilesets.append(tileset)

        self.tilesets.sort(key=lambda ts: ts["firstgid"])

        # Solid terrain tiles
        self.solid_tiles = set(range(27))

        for tile in self.data["tilesets"][0].get("tiles", []):

            properties = {
                prop["name"]: prop["value"]
                for prop in tile.get("properties", [])
            }

            if properties.get("solid", False):
                self.solid_tiles.add(tile["id"])

        # Generate collision rectangles
        self.solid_rects = []

        terrain_firstgid = self.tilesets[0]["firstgid"]

        next_firstgid = (
            self.tilesets[1]["firstgid"]
            if len(self.tilesets) > 1
            else float("inf")
        )

        for layer in self.layers:

            if layer["type"] != "tilelayer":
                continue

            for index, gid in enumerate(layer["data"]):

                if gid == 0:
                    continue

                if not terrain_firstgid <= gid < next_firstgid:
                    continue

                tile_id = gid - terrain_firstgid

                if tile_id in self.solid_tiles:

                    x = (index % layer["width"]) * self.tile_width
                    y = (index // layer["width"]) * self.tile_height

                    self.solid_rects.append(
                        pygame.Rect(
                            x, y,
                            self.tile_width,
                            self.tile_height
                        )
                    )

        # Load doors
        self.doors = []

        for layer in self.layers:

            if layer["type"] != "objectgroup":
                continue

            if layer["name"] != "Doors":
                continue

            for obj in layer["objects"]:

                self.doors.append({
                    "name": obj["name"],
                    "rect": pygame.Rect(
                        obj["x"],
                        obj["y"],
                        obj["width"],
                        obj["height"]
                    )
                })

    def draw(self, screen, camera_x, camera_y):

        screen_width, screen_height = screen.get_size()

        # Visible world boundaries
        left = max(0, int(camera_x // self.tile_width) - 5)
        top = max(0, int(camera_y // self.tile_height) - 5)

        right = int((camera_x + screen_width) // self.tile_width) + 1
        bottom = int((camera_y + screen_height) // self.tile_height) + 1

        for layer in self.layers:

            if layer["type"] != "tilelayer":
                continue

            layer_width = layer["width"]
            layer_height = layer["height"]

            for row in range(top, min(bottom, layer_height)):

                for col in range(left, min(right, layer_width)):

                    index = row * layer_width + col
                    gid = layer["data"][index]

                    if gid == 0:
                        continue

                    # Find matching tileset
                    tileset = max(
                        (
                            ts for ts in self.tilesets
                            if gid >= ts["firstgid"]
                        ),
                        key=lambda ts: ts["firstgid"]
                    )

                    tile_id = gid - tileset["firstgid"]

                    x = col * self.tile_width - camera_x
                    y = row * self.tile_height - camera_y

                    # Image collection
                    if tileset["images"]:

                        image = tileset["images"].get(tile_id)

                        if image is None:
                            continue

                        screen.blit(
                            image,
                            (
                                x,
                                y + self.tile_height - image.get_height()
                            )
                        )

                    # Regular atlas
                    else:

                        tile_col = tile_id % tileset["columns"]
                        tile_row = tile_id // tileset["columns"]

                        source_rect = pygame.Rect(
                            tile_col * tileset["tilewidth"],
                            tile_row * tileset["tileheight"],
                            tileset["tilewidth"],
                            tileset["tileheight"]
                        )

                        screen.blit(
                            tileset["image"],
                            (x, y),
                            source_rect
                        )

    def get_collisions(self, rect):

        return [
            tile for tile in self.solid_rects
            if rect.colliderect(tile)
        ]
