import math
import random
import sys
import pygame

WIDTH, HEIGHT = 1000, 650
FPS = 60
TILE_SIZE = 50

GRAVITY = 1220.0
JUMP_VELOCITY = -620.0
MAX_FALL_SPEED = 880.0

WHITE = (240, 244, 248)
BLACK = (18, 22, 30)
RED = (235, 72, 72)
ORANGE = (255, 155, 50)
CYAN = (60, 220, 255)
GREEN = (75, 225, 130)
YELLOW = (250, 215, 70)
PURPLE = (180, 95, 255)
PINK = (255, 110, 180)
WEB_WHITE = (235, 242, 250)
WEB_SHADOW = (145, 165, 190)
SKIN = (242, 198, 160)
SKIN_DARK = (188, 142, 112)
GUN_METAL = (52, 58, 70)
GUN_DARK = (30, 34, 42)
VEST_OLIVE = (88, 102, 72)
VEST_DARK = (54, 63, 45)
HELMET_CAMO = (98, 112, 82)

WEAPONS = {
    "rifle":   {"name": "Rifle",   "fire_rate": 0.16, "damage": 22,  "speed": 760,  "pellets": 1, "spread": 0.0,  "radius": 5, "color": CYAN,   "shake": 3.5,  "mag_size": 30, "reload_time": 1.25, "pierce": 0},
    "shotgun": {"name": "Shotgun", "fire_rate": 0.50, "damage": 16,  "speed": 650,  "pellets": 5, "spread": 0.28, "radius": 4, "color": ORANGE, "shake": 9.0,  "mag_size": 8,  "reload_time": 1.65, "pierce": 0},
    "sniper":  {"name": "Sniper",  "fire_rate": 0.72, "damage": 78,  "speed": 1280, "pellets": 1, "spread": 0.0,  "radius": 6, "color": YELLOW, "shake": 11.0, "mag_size": 6,  "reload_time": 1.90, "pierce": 1},
    "plasma":  {"name": "Plasma",  "fire_rate": 0.22, "damage": 30,  "speed": 700,  "pellets": 1, "spread": 0.04, "radius": 9, "color": PURPLE, "shake": 5.0,  "mag_size": 20, "reload_time": 1.40, "pierce": 0},
    "smg":     {"name": "SMG",     "fire_rate": 0.08, "damage": 12,  "speed": 800,  "pellets": 1, "spread": 0.12, "radius": 4, "color": PINK,   "shake": 2.2,  "mag_size": 40, "reload_time": 1.05, "pierce": 0},
    "railgun": {"name": "Railgun", "fire_rate": 1.10, "damage": 140, "speed": 1850, "pellets": 1, "spread": 0.0,  "radius": 8, "color": GREEN,  "shake": 14.0, "mag_size": 4,  "reload_time": 2.20, "pierce": 4},
}
WEAPON_ORDER = ["rifle", "shotgun", "sniper", "plasma", "smg", "railgun"]

MAPS = {
    "overworld": {
        "name": "Stage 1: Overworld Outpost",
        "bg_color": (88, 146, 248),
        "grid_color": (70, 122, 212),
        "wall_color": (186, 76, 24),
        "wall_top": (244, 150, 58),
        "prop_color": (215, 195, 120),
        "layout": [
            "######################################",
            "#....................................#",
            "#........B..............C..........B.#",
            "#.....=======......==......=======...#",
            "#....................................#",
            "#..####.........######.........####..#",
            "#........C.....B......B.....C........#",
            "#....=======............=======......#",
            "#.............####..####.............#",
            "#..B....C........................C...#",
            "#.....======....========....======...#",
            "#....................................#",
            "#..###........B........B........###..#",
            "#..........========..========........#",
            "#.....C........................C.....#",
            "#..######.......########.......#######",
            "#........B......C......C......B......#",
            "#....................................#",
            "#..C........B..............B........C#",
            "######################################",
        ],
    },
    "underground": {
        "name": "Stage 2: Subterranean Bunker",
        "bg_color": (18, 24, 44),
        "grid_color": (42, 58, 98),
        "wall_color": (42, 122, 205),
        "wall_top": (112, 205, 255),
        "prop_color": (90, 215, 245),
        "layout": [
            "######################################",
            "#....................................#",
            "#...C.......B..............B.......C.#",
            "#..=====........======........=====..#",
            "#....................................#",
            "#......####..............####........#",
            "#..B..........C......C..........B....#",
            "#....=====....==========....=====....#",
            "#....................................#",
            "#..####.....B....####....B.....####..#",
            "#........C..................C........#",
            "#..=====....==============....=====..#",
            "#..............B........B............#",
            "#..C....###..................###....C#",
            "#..........=====......=====..........#",
            "#..#####........######........#####..#",
            "#.......B......C......C......B.......#",
            "#....................................#",
            "#..B.....C..................C.....B..#",
            "######################################",
        ],
    },
    "castle": {
        "name": "Stage 3: Fortress Citadel",
        "bg_color": (24, 18, 26),
        "grid_color": (72, 54, 76),
        "wall_color": (122, 128, 144),
        "wall_top": (212, 218, 232),
        "prop_color": (235, 110, 75),
        "layout": [
            "######################################",
            "#....................................#",
            "#.....B........C........C........B...#",
            "#..=======....============....=======#",
            "#....................................#",
            "#..####.....B..........B.....####....#",
            "#........C................C..........#",
            "#....=====......######......=====....#",
            "#...............B....B...............#",
            "#..###.....C..............C.....###..#",
            "#......=======........=======........#",
            "#..B............######............B..#",
            "#.....####......C....C......####.....#",
            "#...........=====......=====.........#",
            "#..C....B......................B....C#",
            "#..######.......######.......######..#",
            "#.........C.....B....B.....C.........#",
            "#....................................#",
            "#..B..........C..........C........B..#",
            "######################################",
        ],
    },
}
MAP_ORDER = ["overworld", "underground", "castle"]
WAVES_PER_STAGE = 3
STAGE_TRANSITION_DURATION = 3.5

CHARACTERS = {
    "1": {"name": "Vanguard", "color": CYAN,   "speed": 310, "max_hp": 120, "max_shield": 100, "fire_rate_mult": 1.0,  "damage_mult": 1.0,  "default_weapon": "rifle"},
    "2": {"name": "Titan",    "color": YELLOW, "speed": 235, "max_hp": 200, "max_shield": 120, "fire_rate_mult": 1.12, "damage_mult": 1.25, "default_weapon": "shotgun"},
    "3": {"name": "Striker",  "color": PURPLE, "speed": 370, "max_hp": 90,  "max_shield": 80,  "fire_rate_mult": 0.78, "damage_mult": 0.92, "default_weapon": "smg"},
    "4": {"name": "Phantom",  "color": PINK,   "speed": 355, "max_hp": 105, "max_shield": 110, "fire_rate_mult": 0.88, "damage_mult": 1.15, "default_weapon": "sniper"},
    "5": {"name": "Bastion",  "color": GREEN,  "speed": 215, "max_hp": 240, "max_shield": 160, "fire_rate_mult": 1.05, "damage_mult": 1.15, "default_weapon": "railgun"},
}


def darken(color, factor=0.55):
    return tuple(max(0, min(255, int(c * factor))) for c in color)


class SoundBank:
    def __init__(self):
        self.enabled = False
        self.muted = False
        self.sounds = {}
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
            self.enabled = True
            self.sounds["shot"] = self._tone(420, 0.05, 0.14)
            self.sounds["heavy"] = self._tone(150, 0.12, 0.20)
            self.sounds["hit"] = self._tone(760, 0.04, 0.12)
            self.sounds["pickup"] = self._tone(980, 0.09, 0.15)
            self.sounds["explosion"] = self._tone(95, 0.28, 0.28)
            self.sounds["skill"] = self._tone(1180, 0.16, 0.22)
            self.sounds["web"] = self._chime([540, 920, 680], 0.035, 0.15)
            self.sounds["reload_start"] = self._chime([360, 290], 0.06, 0.14)
            self.sounds["reload_done"] = self._chime([620, 880], 0.07, 0.16)
            self.sounds["wave_clear"] = self._chime([523, 659, 784], 0.10, 0.18)
            self.sounds["level_up"] = self._chime([523, 659, 784, 1046], 0.13, 0.22)
            self.sounds["gameover"] = self._chime([330, 260, 190], 0.18, 0.22)
        except Exception:
            self.enabled = False

    def _tone(self, freq, duration, volume):
        sr = 22050
        n = int(sr * duration)
        buf = bytearray()
        for i in range(n):
            t = i / sr
            env = 1.0 - (i / max(1, n))
            noise = random.uniform(-0.25, 0.25) if freq < 120 else 0.0
            val = (math.sin(2 * math.pi * freq * t) + noise) * env * volume
            sample = int(max(-32767, min(32767, val * 32767)))
            buf += sample.to_bytes(2, "little", signed=True)
        return pygame.mixer.Sound(buffer=bytes(buf))

    def _chime(self, freqs, step_dur, volume):
        sr = 22050
        buf = bytearray()
        for freq in freqs:
            n = int(sr * step_dur)
            for i in range(n):
                t = i / sr
                env = (1.0 - (i / max(1, n))) ** 1.4
                val = math.sin(2 * math.pi * freq * t) * env * volume
                sample = int(max(-32767, min(32767, val * 32767)))
                buf += sample.to_bytes(2, "little", signed=True)
        return pygame.mixer.Sound(buffer=bytes(buf))

    def play(self, name):
        if self.enabled and not self.muted and name in self.sounds:
            self.sounds[name].play()


class Camera:
    def __init__(self, world_w, world_h):
        self.world_w, self.world_h = world_w, world_h
        self.x = self.y = 0.0

    def update(self, dt, tx, ty):
        dx = max(0.0, min(max(0, self.world_w - WIDTH), tx - WIDTH * 0.5))
        dy = max(0.0, min(max(0, self.world_h - HEIGHT), ty - HEIGHT * 0.55))
        t = min(1.0, dt * 7.5)
        self.x += (dx - self.x) * t
        self.y += (dy - self.y) * t


class Crate:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x + 6, y + 6, TILE_SIZE - 12, TILE_SIZE - 12)
        self.hp = 65
        self.hit_timer = 0.0
        self.destroyed = False

    def take_damage(self, dmg):
        self.hp -= dmg
        self.hit_timer = 0.12
        if self.hp <= 0:
            self.destroyed = True

    def update(self, dt):
        self.hit_timer = max(0.0, self.hit_timer - dt)

    def draw(self, surf, cx, cy):
        r = pygame.Rect(self.rect.x - cx, self.rect.y - cy, self.rect.width, self.rect.height)
        pygame.draw.rect(surf, WHITE if self.hit_timer > 0 else (168, 122, 72), r, border_radius=4)
        pygame.draw.rect(surf, BLACK, r, 2, border_radius=4)
        pygame.draw.line(surf, darken((168, 122, 72), 0.65), (r.left + 4, r.top + 4), (r.right - 4, r.bottom - 4), 2)


class ExplosiveBarrel:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x + 10, y + 6, TILE_SIZE - 20, TILE_SIZE - 8)
        self.hp = 45
        self.hit_timer = 0.0
        self.exploded = False

    def take_damage(self, dmg):
        self.hp -= dmg
        self.hit_timer = 0.12
        if self.hp <= 0:
            self.exploded = True

    def update(self, dt):
        self.hit_timer = max(0.0, self.hit_timer - dt)

    def draw(self, surf, cx, cy):
        r = pygame.Rect(self.rect.x - cx, self.rect.y - cy, self.rect.width, self.rect.height)
        pygame.draw.rect(surf, WHITE if self.hit_timer > 0 else (210, 48, 48), r, border_radius=6)
        pygame.draw.rect(surf, BLACK, r, 2, border_radius=6)
        pygame.draw.rect(surf, YELLOW, (r.x, r.centery - 5, r.width, 10))


class FloatingText:
    def __init__(self, x, y, text, color):
        self.x, self.y, self.text, self.color = x, y, text, color
        self.life = 0.85

    def update(self, dt):
        self.life -= dt
        self.y -= 48 * dt

    def draw(self, surf, font, cx, cy):
        if self.life > 0:
            lbl = font.render(self.text, True, self.color)
            surf.blit(lbl, lbl.get_rect(center=(int(self.x - cx), int(self.y - cy))))


class Pickup:
    def __init__(self, x, y, kind):
        self.x, self.y, self.kind = x, y, kind
        self.vy = -160.0
        self.radius = 11
        self.life = 18.0
        self.t = random.uniform(0, math.tau)

    def update(self, dt, walls, one_ways, ww, wh):
        self.life -= dt
        self.t += dt * 5
        self.vy = min(MAX_FALL_SPEED, self.vy + GRAVITY * 0.6 * dt)
        self.x, self.y, _, self.vy, _ = move_body_side_scroller(
            self.x, self.y, 0, self.vy, self.radius, dt, walls, one_ways, False, ww, wh
        )

    def draw(self, surf, glow, cx, cy):
        col = GREEN if self.kind == "hp" else CYAN
        bob = math.sin(self.t) * 3
        sx, sy = self.x - cx, self.y - cy + bob
        glow.draw_glow(surf, sx, sy, col, 22, 0.65)
        pygame.draw.circle(surf, col, (int(sx), int(sy)), self.radius)
        pygame.draw.circle(surf, WHITE, (int(sx), int(sy)), self.radius, 2)


class GlowCache:
    def __init__(self):
        self._cache = {}

    def get(self, color, radius, intensity=1.0):
        key = (color, int(radius), round(intensity, 1))
        if key in self._cache:
            return self._cache[key]
        if len(self._cache) > 128:
            self._cache.clear()
        r = max(4, int(radius))
        surf = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        for i in range(6, 0, -1):
            t = i / 6
            alpha = max(0, min(255, int(((1.0 - t) ** 2.2) * 70 * intensity)))
            pygame.draw.circle(surf, (*color, alpha), (r, r), max(1, int(r * t)))
        self._cache[key] = surf
        return surf

    def draw_glow(self, surf, x, y, color, radius, intensity=1.0):
        sp = self.get(color, radius, intensity)
        surf.blit(sp, (int(x - sp.get_width() // 2), int(y - sp.get_height() // 2)), special_flags=pygame.BLEND_RGB_ADD)


def parse_map(map_cfg):
    raw_layout = map_cfg["layout"]
    max_cols = max(len(r) for r in raw_layout)
    layout = [r.ljust(max_cols, "#") for r in raw_layout]
    wh = len(layout) * TILE_SIZE
    ww = max_cols * TILE_SIZE
    walls, one_ways, crates, barrels, props = [], [], [], [], []
    for r, row in enumerate(layout):
        for c, ch in enumerate(row):
            x, y = c * TILE_SIZE, r * TILE_SIZE
            if ch == "#":
                walls.append(pygame.Rect(x, y, TILE_SIZE, TILE_SIZE))
            elif ch == "=":
                one_ways.append(pygame.Rect(x, y + TILE_SIZE - 14, TILE_SIZE, 14))
            elif ch == "C":
                crates.append(Crate(x, y))
            elif ch == "B":
                barrels.append(ExplosiveBarrel(x, y))
            elif ch == "." and r == len(layout) - 2 and c % 6 == 3:
                props.append((x + TILE_SIZE // 2, y + TILE_SIZE))
    return ww, wh, walls, one_ways, crates, barrels, props


def move_body_side_scroller(x, y, vx, vy, radius, dt, walls, one_ways, drop_through, ww, wh, extra_rects=None):
    nx = max(radius, min(ww - radius, x + vx * dt))
    colliders = list(walls) + (list(extra_rects) if extra_rects else [])
    rect_x = pygame.Rect(nx - radius, y - radius, radius * 2, radius * 2)
    for w in colliders:
        if rect_x.colliderect(w):
            nx = (w.left - radius) if vx > 0 else (w.right + radius)
            vx = 0
            rect_x = pygame.Rect(nx - radius, y - radius, radius * 2, radius * 2)

    prev_bottom = y + radius
    ny = y + vy * dt
    on_ground = False
    rect_y = pygame.Rect(nx - radius, ny - radius, radius * 2, radius * 2)
    for w in colliders:
        if rect_y.colliderect(w):
            if vy > 0:
                ny = w.top - radius
                vy = 0
                on_ground = True
            elif vy < 0:
                ny = w.bottom + radius
                vy = 0
            rect_y = pygame.Rect(nx - radius, ny - radius, radius * 2, radius * 2)

    if not drop_through and vy >= 0:
        for p in one_ways:
            if prev_bottom <= p.top + 8 and (ny + radius) >= p.top and (nx + radius) > p.left + 4 and (nx - radius) < p.right - 4:
                ny = p.top - radius
                vy = 0
                on_ground = True
                break

    if ny > wh - radius:
        ny = wh - radius
        vy = 0
        on_ground = True
    return nx, ny, vx, vy, on_ground


def point_hits_wall(x, y, radius, walls):
    rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
    return any(rect.colliderect(w) for w in walls)


def has_line_of_sight(x1, y1, x2, y2, walls, steps=14):
    for i in range(1, steps):
        t = i / steps
        if any(w.collidepoint(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t) for w in walls):
            return False
    return True


def find_anchor_point(x1, y1, aim_x, aim_y, walls, one_ways, max_dist=520):
    ang = math.atan2(aim_y - y1, aim_x - x1)
    if math.sin(ang) > 0.25:
        ang = -0.65 if math.cos(ang) >= 0 else -math.pi + 0.65
    steps = 44
    for i in range(1, steps + 1):
        d = (i / steps) * max_dist
        px = x1 + math.cos(ang) * d
        py = y1 + math.sin(ang) * d
        for w in walls:
            if w.collidepoint(px, py):
                return (px, py), True
        for p in one_ways:
            if p.collidepoint(px, py):
                return (px, py), True
    return (x1 + math.cos(ang) * min(max_dist, 320), y1 + math.sin(ang) * min(max_dist, 320)), False


def draw_weapon_shape(surf, x, y, angle, weapon_key, scale=1.0, recoil=0.0, flash=False):
    accent = WHITE if flash else WEAPONS[weapon_key]["color"]
    w_surf = pygame.Surface((64, 28), pygame.SRCALPHA)
    pygame.draw.rect(w_surf, GUN_DARK, (8, 10, 32, 8), border_radius=2)
    pygame.draw.rect(w_surf, accent, (22, 12, 16, 4))
    if scale != 1.0:
        w_surf = pygame.transform.smoothscale(w_surf, (max(1, int(64 * scale)), max(1, int(28 * scale))))
    rot = pygame.transform.rotate(w_surf, -math.degrees(angle))
    rx = x - math.cos(angle) * recoil * 8
    ry = y - math.sin(angle) * recoil * 8
    surf.blit(rot, rot.get_rect(center=(int(rx), int(ry))))


def draw_side_character(surf, x, y, aim_angle, suit_color, accent_color, walk_phase=0.0, scale=1.0,
                        hit_flash=False, is_player=True, is_boss=False, on_ground=True,
                        weapon_key="rifle", recoil=0.0, muzzle_flash=False, expression="normal", swinging=False):
    cx, cy = int(x), int(y)
    facing = -1 if math.cos(aim_angle) < 0 else 1
    base = WHITE if hit_flash else suit_color
    dark = WHITE if hit_flash else darken(suit_color, 0.45)
    skin = WHITE if hit_flash else (SKIN if is_player else SKIN_DARK)
    vest = WHITE if hit_flash else (VEST_OLIVE if is_player else darken(VEST_DARK, 0.85))
    helmet = WHITE if hit_flash else (HELMET_CAMO if is_player else darken(RED, 0.65))

    pygame.draw.rect(surf, base, (cx - facing * 13 * scale - 6 * scale, cy - 12 * scale, 12 * scale, 19 * scale), border_radius=4)
    stride = 7.0 * scale if swinging else (0 if not on_ground else math.sin(walk_phase) * 8.5 * scale)
    for off in (-stride, stride):
        pygame.draw.line(surf, dark, (cx, cy + 5 * scale), (cx + off, cy + 19 * scale), max(3, int(6.5 * scale)))
    pygame.draw.rect(surf, vest, (cx - 11 * scale, cy - 11 * scale, 22 * scale, 20 * scale), border_radius=5)

    hx, hy = cx + facing * 2.5 * scale, cy - 21 * scale
    hr = 11.2 * scale
    pygame.draw.circle(surf, skin, (int(hx), int(hy)), int(hr))
    pygame.draw.arc(surf, helmet, (hx - hr - 1, hy - hr - 2, hr * 2 + 2, hr * 1.65), 0, math.pi, max(4, int(7 * scale)))
    if swinging:
        pygame.draw.line(surf, RED, (hx - 5 * scale, hy - 2 * scale), (hx + 6 * scale, hy - 2 * scale), 2)
    if is_boss:
        pygame.draw.polygon(surf, YELLOW, [(hx - 9 * scale, hy - 10 * scale), (hx - 13 * scale, hy - 22 * scale), (hx - 2 * scale, hy - 13 * scale)])
        pygame.draw.polygon(surf, YELLOW, [(hx + 9 * scale, hy - 10 * scale), (hx + 13 * scale, hy - 22 * scale), (hx + 2 * scale, hy - 13 * scale)])
    draw_weapon_shape(surf, cx + math.cos(aim_angle) * 14 * scale, cy - 2 * scale + math.sin(aim_angle) * 14 * scale,
                      aim_angle, weapon_key, scale * 0.95, recoil, muzzle_flash)


class CameraShake:
    def __init__(self):
        self.trauma = 0.0

    def add(self, a):
        self.trauma = min(1.0, self.trauma + a)

    def update(self, dt):
        self.trauma = max(0.0, self.trauma - dt * 2.2)

    def offset(self):
        m = (self.trauma ** 2) * 18.0
        return (random.uniform(-m, m), random.uniform(-m, m)) if m > 0.2 else (0, 0)


class Particle:
    def __init__(self, x, y, vx, vy, color, radius, life, drag=0.92):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.color, self.radius, self.life, self.max_life = color, radius, life, life
        self.drag = drag

    def update(self, dt):
        self.life -= dt
        self.vy += GRAVITY * 0.35 * dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        f = self.drag ** (dt * 60)
        self.vx *= f
        self.vy *= f

    def draw(self, surf, cx, cy):
        if self.life > 0:
            r = max(1, int(self.radius * (self.life / self.max_life)))
            pygame.draw.circle(surf, self.color, (int(self.x - cx), int(self.y - cy)), r)


class Projectile:
    def __init__(self, x, y, angle, speed, damage, radius, color, from_player, pierce=0):
        self.x, self.y = x, y
        self.vx, self.vy = math.cos(angle) * speed, math.sin(angle) * speed
        self.damage, self.radius, self.color, self.from_player = damage, radius, color, from_player
        self.pierce = pierce
        self.hit_ids = set()
        self.life = 1.8

    def update(self, dt):
        self.life -= dt
        self.x += self.vx * dt
        self.y += self.vy * dt

    def draw(self, surf, glow, cx, cy):
        sx, sy = self.x - cx, self.y - cy
        glow.draw_glow(surf, sx, sy, self.color, self.radius * 2.5, 0.7)
        if self.pierce >= 1 and self.from_player:
            tx = sx - self.vx * 0.035
            ty = sy - self.vy * 0.035
            pygame.draw.line(surf, self.color, (int(tx), int(ty)), (int(sx), int(sy)), max(2, self.radius))
        pygame.draw.circle(surf, self.color, (int(sx), int(sy)), self.radius)


class Enemy:
    def __init__(self, x, y, wave, role="gunner", is_boss=False):
        self.x, self.y = x, y
        self.vx = self.vy = 0.0
        self.role, self.is_boss = role, is_boss
        self.radius = 22 if is_boss else 15
        self.on_ground = False
        base_hp = 360 if is_boss else (45 if role == "rusher" else (70 if role == "sniper" else 60))
        self.max_hp = base_hp + wave * (40 if is_boss else 10)
        self.hp = self.max_hp
        self.speed = (105 if is_boss else (205 if role == "rusher" else (115 if role == "sniper" else 148))) + min(55, wave * 4)
        self.color = RED if is_boss else (PURPLE if role == "sniper" else (PINK if role == "rusher" else ORANGE))
        self.weapon = "railgun" if is_boss else ("sniper" if role == "sniper" else ("smg" if role == "rusher" else "rifle"))
        self.walk_phase = random.uniform(0, math.tau)
        self.hit_timer = 0.0
        self.fire_cd = random.uniform(0.9, 1.7)
        self.jump_cd = random.uniform(0.5, 1.2)
        self.strafe_dir = random.choice([-1, 1])
        self.strafe_timer = random.uniform(1.0, 2.4)
        self.dir = -1
        self.web_slow_timer = 0.0

    def update(self, dt, player, walls, one_ways, extra_rects, projectiles, ww, wh):
        self.hit_timer = max(0.0, self.hit_timer - dt)
        self.web_slow_timer = max(0.0, self.web_slow_timer - dt)
        self.fire_cd -= dt
        self.jump_cd -= dt
        self.strafe_timer -= dt
        if self.strafe_timer <= 0:
            self.strafe_dir = random.choice([-1, 1])
            self.strafe_timer = random.uniform(1.1, 2.6)

        slow_mult = 0.35 if self.web_slow_timer > 0 else 1.0
        dx, dy = player.x - self.x, player.y - self.y
        dist = math.hypot(dx, dy)
        los = has_line_of_sight(self.x, self.y - 6, player.x, player.y - 6, walls)

        if dist > 860:
            self.dir = self.strafe_dir
            tvx = self.dir * self.speed * 0.65 * slow_mult
        elif self.hp < self.max_hp * 0.28 and not self.is_boss and self.role != "rusher":
            self.dir = -1 if dx >= 0 else 1
            tvx = self.dir * self.speed * 1.15 * slow_mult
        elif los and dist < 680:
            self.dir = 1 if dx >= 0 else -1
            tvx = self.strafe_dir * self.speed * 0.85 * slow_mult
        else:
            self.dir = 1 if dx >= 0 else -1
            tvx = self.dir * self.speed * slow_mult if abs(dx) > 55 else 0.0

        self.vx += (tvx - self.vx) * min(1.0, dt * 8.5)
        blocked = point_hits_wall(self.x + self.dir * (self.radius + 16), self.y, self.radius * 0.6, walls)
        drop_through = (player.y > self.y + 70 and self.on_ground and random.random() < 0.03)
        if self.on_ground and self.jump_cd <= 0 and not drop_through and (blocked or (player.y < self.y - 60 and random.random() < 0.09)):
            self.vy = JUMP_VELOCITY * 0.96
            self.on_ground = False
            self.jump_cd = random.uniform(0.8, 1.5)

        self.vy = min(MAX_FALL_SPEED, self.vy + GRAVITY * dt)
        self.x, self.y, self.vx, self.vy, self.on_ground = move_body_side_scroller(
            self.x, self.y, self.vx, self.vy, self.radius, dt, walls, one_ways, drop_through, ww, wh, extra_rects
        )
        if abs(self.vx) > 15:
            self.walk_phase += dt * 11

        angle = math.atan2(dy, dx)
        if self.fire_cd <= 0 and los and dist < 820:
            rate_pen = 1.6 if self.web_slow_timer > 0 else 1.0
            if self.is_boss:
                self.fire_cd = 1.45 * rate_pen
                for sp in (-0.24, -0.1, 0.0, 0.1, 0.24):
                    projectiles.append(Projectile(self.x, self.y, angle + sp, 390, 15, 6, RED, False))
            elif self.role == "sniper":
                self.fire_cd = 2.35 * rate_pen
                projectiles.append(Projectile(self.x, self.y, angle, 780, 26, 5, YELLOW, False))
            elif self.role == "rusher":
                self.fire_cd = 1.05 * rate_pen
                projectiles.append(Projectile(self.x, self.y, angle + random.uniform(-0.14, 0.14), 410, 9, 4, PINK, False))
            else:
                self.fire_cd = 1.85 * rate_pen
                projectiles.append(Projectile(self.x, self.y, angle + random.uniform(-0.06, 0.06), 350, 11, 5, RED, False))

    def draw(self, surf, glow, cx, cy):
        sx, sy = self.x - cx, self.y - cy
        scale = 1.35 if self.is_boss else 1.0
        angle = 0 if self.dir > 0 else math.pi
        draw_side_character(surf, sx, sy, angle, self.color, YELLOW, self.walk_phase, scale, self.hit_timer > 0,
                            False, self.is_boss, self.on_ground, self.weapon)
        if self.web_slow_timer > 0:
            pygame.draw.circle(surf, WEB_WHITE, (int(sx), int(sy)), int(22 * scale), 2)
        bw = int(46 * scale)
        bx, by = int(sx - bw // 2), int(sy - 44 * scale)
        pygame.draw.rect(surf, BLACK, (bx - 1, by - 1, bw + 2, 7))
        pygame.draw.rect(surf, RED, (bx, by, int(bw * max(0.0, self.hp / self.max_hp)), 5))


class Player:
    def __init__(self, cfg):
        self.cfg = cfg
        self.x, self.y = 140.0, 260.0
        self.vx = self.vy = 0.0
        self.radius = 16
        self.on_ground = False
        self.jumps_left = 2
        self.max_hp, self.hp = cfg["max_hp"], cfg["max_hp"]
        self.max_shield, self.shield = cfg["max_shield"], cfg["max_shield"]
        self.shield_delay = 0.0
        self.weapon = cfg["default_weapon"]
        self.ammo = {k: v["mag_size"] for k, v in WEAPONS.items()}
        self.reloading = False
        self.reload_timer = self.reload_duration = self.fire_cd = 0.0
        self.walk_phase = self.hit_timer = self.happy_timer = self.aim_angle = self.muzzle_flash = self.recoil = 0.0
        self.hitmarker_timer = 0.0

        self.kill_streak = 0
        self.skills_ready = {"overdrive": False, "shield": False, "strike": False}
        self.overdrive_timer = 0.0
        self.invuln_timer = 0.0

        self.web_active = False
        self.web_anchor = (0.0, 0.0)
        self.web_length = 0.0
        self.web_timer = 0.0
        self.web_cooldown = 0.0
        self.web_max_cooldown = 1.4

    def add_kill(self, floating_texts, sfx):
        self.kill_streak += 1
        if self.kill_streak == 3 and not self.skills_ready["overdrive"]:
            self.skills_ready["overdrive"] = True
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 45, "SKILL UNLOCKED: [Z] OVERDRIVE!", YELLOW))
        elif self.kill_streak == 4 and not self.skills_ready["shield"]:
            self.skills_ready["shield"] = True
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 45, "SKILL UNLOCKED: [X] SHIELD!", CYAN))
        elif self.kill_streak >= 5 and not self.skills_ready["strike"]:
            self.skills_ready["strike"] = True
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 45, "SKILL UNLOCKED: [C] STRIKE!", ORANGE))

    def use_skill_overdrive(self, floating_texts, sfx):
        if self.skills_ready["overdrive"]:
            self.skills_ready["overdrive"] = False
            self.overdrive_timer = 6.0
            self.ammo[self.weapon] = WEAPONS[self.weapon]["mag_size"]
            self.reloading = False
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 40, "OVERDRIVE ACTIVE!", YELLOW))

    def use_skill_shield(self, floating_texts, sfx):
        if self.skills_ready["shield"]:
            self.skills_ready["shield"] = False
            self.shield = self.max_shield
            self.hp = min(self.max_hp, self.hp + 45)
            self.invuln_timer = 3.0
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 40, "SHIELD & HEAL!", CYAN))

    def use_skill_strike(self, enemies, crates, barrels, particles, floating_texts, shake, sfx):
        if self.skills_ready["strike"]:
            self.skills_ready["strike"] = False
            self.kill_streak = 0
            floating_texts.append(FloatingText(self.x, self.y - 45, "ORBITAL STRIKE!", ORANGE))
            trigger_explosion(self.x, self.y, 360, 180, enemies, crates, barrels, particles, floating_texts, shake, sfx, self, ignore_player=True)

    def try_web_swing(self, world_mouse, walls, one_ways, enemies, particles, floating_texts, sfx):
        if self.web_cooldown > 0:
            return
        snared = 0
        for e in enemies:
            if math.hypot(e.x - world_mouse[0], e.y - world_mouse[1]) <= 95:
                e.web_slow_timer = 3.0
                e.hit_timer = 0.15
                snared += 1
        if snared > 0:
            floating_texts.append(FloatingText(world_mouse[0], world_mouse[1] - 18, "WEB SNARE!", WEB_WHITE))

        anchor, hit_wall = find_anchor_point(self.x, self.y, world_mouse[0], world_mouse[1], walls, one_ways, max_dist=540)
        self.web_anchor = anchor
        dist = max(90.0, math.hypot(anchor[0] - self.x, anchor[1] - self.y))
        self.web_length = min(dist * 0.85, 360.0)
        self.web_active = True
        self.web_timer = 1.15 if hit_wall else 0.35
        self.web_cooldown = self.web_max_cooldown
        self.jumps_left = 2

        ang = math.atan2(anchor[1] - self.y, anchor[0] - self.x)
        zip_speed = 540 if hit_wall else 460
        self.vx = self.vx * 0.35 + math.cos(ang) * zip_speed
        self.vy = self.vy * 0.35 + math.sin(ang) * zip_speed - 110
        sfx.play("web")
        for _ in range(12):
            pang = ang + random.uniform(-0.6, 0.6)
            pspd = random.uniform(110, 320)
            particles.append(Particle(self.x, self.y, math.cos(pang) * pspd, math.sin(pang) * pspd, WEB_WHITE, 4, 0.35))

    def release_web(self, jump_boost=False):
        if self.web_active:
            self.web_active = False
            if jump_boost:
                self.vy = min(self.vy, JUMP_VELOCITY * 0.82)
                self.vx *= 1.15

    def set_weapon(self, k):
        if k in WEAPONS and k != self.weapon:
            self.weapon = k
            self.reloading = False
            self.recoil = 0.35

    def switch_weapon(self, step):
        self.set_weapon(WEAPON_ORDER[(WEAPON_ORDER.index(self.weapon) + step) % len(WEAPON_ORDER)])

    def start_reload(self, sfx=None):
        mag = WEAPONS[self.weapon]["mag_size"]
        if not self.reloading and self.ammo[self.weapon] < mag:
            self.reloading = True
            self.reload_duration = WEAPONS[self.weapon]["reload_time"]
            self.reload_timer = self.reload_duration
            if sfx:
                sfx.play("reload_start")

    def try_jump(self):
        if self.web_active:
            self.release_web(jump_boost=True)
            return
        if self.jumps_left > 0:
            self.vy = JUMP_VELOCITY if self.jumps_left == 2 else JUMP_VELOCITY * 0.9
            self.on_ground = False
            self.jumps_left -= 1

    def fire(self, projectiles, particles, shake, sfx):
        if self.fire_cd > 0 or self.reloading:
            return
        if self.ammo[self.weapon] <= 0:
            self.start_reload(sfx)
            return
        w = WEAPONS[self.weapon]
        if self.overdrive_timer <= 0:
            self.ammo[self.weapon] -= 1
        rate_mult = 0.5 if self.overdrive_timer > 0 else 1.0
        self.fire_cd = w["fire_rate"] * self.cfg["fire_rate_mult"] * rate_mult
        dmg = w["damage"] * self.cfg["damage_mult"] * (1.25 if self.overdrive_timer > 0 else 1.0)
        self.muzzle_flash = 0.07
        self.recoil = min(1.0, self.recoil + 0.65)
        sfx.play("heavy" if self.weapon in ("shotgun", "sniper", "railgun") else "shot")
        for _ in range(w["pellets"]):
            ang = self.aim_angle + random.uniform(-w["spread"], w["spread"])
            projectiles.append(
                Projectile(
                    self.x + math.cos(ang) * 32,
                    self.y - 2 + math.sin(ang) * 32,
                    ang,
                    w["speed"],
                    dmg,
                    w["radius"],
                    w["color"],
                    True,
                    pierce=w["pierce"],
                )
            )
        shake.add(w["shake"] * 0.03)
        if self.ammo[self.weapon] <= 0:
            self.start_reload(sfx)

    def update(self, dt, keys, world_mouse, firing, walls, one_ways, extra_rects, projectiles, particles, shake, ww, wh, sfx):
        self.fire_cd = max(0.0, self.fire_cd - dt)
        self.hit_timer = max(0.0, self.hit_timer - dt)
        self.hitmarker_timer = max(0.0, self.hitmarker_timer - dt)
        self.happy_timer = max(0.0, self.happy_timer - dt)
        self.muzzle_flash = max(0.0, self.muzzle_flash - dt)
        self.recoil = max(0.0, self.recoil - dt * 4.5)
        self.overdrive_timer = max(0.0, self.overdrive_timer - dt)
        self.invuln_timer = max(0.0, self.invuln_timer - dt)
        self.web_cooldown = max(0.0, self.web_cooldown - dt)

        if self.reloading:
            self.reload_timer -= dt
            if self.reload_timer <= 0:
                self.ammo[self.weapon] = WEAPONS[self.weapon]["mag_size"]
                self.reloading = False
                self.reload_timer = 0.0
                sfx.play("reload_done")
        if self.shield_delay > 0:
            self.shield_delay -= dt
        elif self.shield < self.max_shield:
            self.shield = min(self.max_shield, self.shield + 14 * dt)

        spd = self.cfg["speed"] * (1.35 if self.overdrive_timer > 0 else 1.0)
        move_dir = (1 if keys[pygame.K_d] or keys[pygame.K_RIGHT] else 0) - (1 if keys[pygame.K_a] or keys[pygame.K_LEFT] else 0)
        drop_through = bool(keys[pygame.K_s] or keys[pygame.K_DOWN])

        if self.web_active:
            self.web_timer -= dt
            ax, ay = self.web_anchor
            dx, dy = ax - self.x, ay - self.y
            dist = max(1.0, math.hypot(dx, dy))
            nx, ny = dx / dist, dy / dist
            self.vx += (move_dir * spd * 0.75 + nx * 380) * dt
            self.vy += (GRAVITY * 0.48 + ny * 380) * dt
            if dist > self.web_length:
                rad_vel = self.vx * nx + self.vy * ny
                if rad_vel < 0:
                    self.vx -= rad_vel * nx
                    self.vy -= rad_vel * ny
                self.x = ax - nx * self.web_length
                self.y = ay - ny * self.web_length
                self.web_length = max(95.0, self.web_length - 110 * dt)
            if self.web_timer <= 0:
                self.web_active = False
        else:
            self.vx += (move_dir * spd - self.vx) * min(1.0, dt * 14)
            self.vy = min(MAX_FALL_SPEED, self.vy + GRAVITY * dt)

        self.x, self.y, self.vx, self.vy, self.on_ground = move_body_side_scroller(
            self.x, self.y, self.vx, self.vy, self.radius, dt, walls, one_ways, drop_through, ww, wh, extra_rects
        )
        if self.on_ground:
            self.jumps_left = 2
            if self.web_active and self.web_timer < 0.85:
                self.web_active = False
        if abs(self.vx) > 20 and self.on_ground:
            self.walk_phase += dt * 13
        self.aim_angle = math.atan2(world_mouse[1] - self.y, world_mouse[0] - self.x)
        if firing:
            self.fire(projectiles, particles, shake, sfx)

    def take_damage(self, amt):
        if self.invuln_timer > 0:
            return
        self.hit_timer = 0.25
        self.shield_delay = 2.8
        if self.shield > 0:
            ab = min(self.shield, amt)
            self.shield -= ab
            amt -= ab
        self.hp = max(0, self.hp - amt)

    def draw(self, surf, glow, font, cx, cy):
        sx, sy = self.x - cx, self.y - cy
        if self.web_active:
            ax, ay = self.web_anchor[0] - cx, self.web_anchor[1] - cy
            pygame.draw.line(surf, WEB_SHADOW, (int(sx), int(sy - 4)), (int(ax), int(ay)), 5)
            pygame.draw.line(surf, WEB_WHITE, (int(sx), int(sy - 4)), (int(ax), int(ay)), 2)
            pygame.draw.circle(surf, WEB_WHITE, (int(ax), int(ay)), 5)

        aura_color = RED if self.web_active else (YELLOW if self.overdrive_timer > 0 else self.cfg["color"])
        glow.draw_glow(surf, sx, sy, aura_color, 44 if self.overdrive_timer > 0 else 36, 0.55)
        if self.invuln_timer > 0:
            pygame.draw.circle(surf, CYAN, (int(sx), int(sy)), 30, 3)
        draw_side_character(surf, sx, sy, self.aim_angle, RED if self.web_active else self.cfg["color"], WHITE,
                            self.walk_phase, 1.05, self.hit_timer > 0, True, False, self.on_ground,
                            self.weapon, self.recoil, self.muzzle_flash > 0, swinging=self.web_active)

        if self.reloading and self.reload_duration > 0:
            progress = max(0.0, min(1.0, 1.0 - (self.reload_timer / self.reload_duration)))
            bw, bh = 64, 7
            bx, by = int(sx - bw // 2), int(sy - 56)
            pygame.draw.rect(surf, BLACK, (bx - 1, by - 1, bw + 2, bh + 2), border_radius=3)
            pygame.draw.rect(surf, YELLOW, (bx, by, int(bw * progress), bh), border_radius=3)
            txt = font.render(f"RELOAD {self.reload_timer:.1f}s", True, YELLOW)
            surf.blit(txt, txt.get_rect(center=(int(sx), by - 11)))


def draw_map(surf, map_cfg, walls, one_ways, props, cx, cy):
    surf.fill(map_cfg["bg_color"])
    for x in range(int(cx // TILE_SIZE) * TILE_SIZE, int(cx + WIDTH) + TILE_SIZE, TILE_SIZE):
        pygame.draw.line(surf, map_cfg["grid_color"], (x - cx, 0), (x - cx, HEIGHT), 1)
    for y in range(int(cy // TILE_SIZE) * TILE_SIZE, int(cy + HEIGHT) + TILE_SIZE, TILE_SIZE):
        pygame.draw.line(surf, map_cfg["grid_color"], (0, y - cy), (WIDTH, y - cy), 1)
    for px, py in props:
        sx, sy = int(px - cx), int(py - cy)
        pygame.draw.rect(surf, (45, 50, 60), (sx - 3, sy - 95, 6, 95))
        pygame.draw.circle(surf, map_cfg["prop_color"], (sx, sy - 97), 6)
    for p in one_ways:
        r = pygame.Rect(p.x - cx, p.y - cy, p.width, p.height)
        pygame.draw.rect(surf, map_cfg["wall_top"], r, border_radius=3)
    for w in walls:
        r = pygame.Rect(w.x - cx, w.y - cy, w.width, w.height)
        pygame.draw.rect(surf, map_cfg["wall_color"], r)
        pygame.draw.rect(surf, map_cfg["wall_top"], pygame.Rect(r.x, r.y, r.width, 10))
        pygame.draw.rect(surf, BLACK, r, 2)


def draw_minimap(surf, ww, wh, walls, player, enemies, cx, cy):
    mw, mh = 190, 100
    mx0, my0 = WIDTH - mw - 14, 14
    pygame.draw.rect(surf, (12, 16, 24), (mx0, my0, mw, mh), border_radius=6)
    pygame.draw.rect(surf, (90, 110, 140), (mx0, my0, mw, mh), 2, border_radius=6)
    sx, sy = mw / ww, mh / wh
    for w in walls[::2]:
        pygame.draw.rect(surf, (80, 90, 110), (mx0 + w.x * sx, my0 + w.y * sy, max(2, w.width * sx), max(2, w.height * sy)))
    pygame.draw.rect(surf, WHITE, (mx0 + cx * sx, my0 + cy * sy, WIDTH * sx, HEIGHT * sy), 1)
    for e in enemies:
        pygame.draw.circle(surf, YELLOW if e.is_boss else RED, (int(mx0 + e.x * sx), int(my0 + e.y * sy)), 3 if e.is_boss else 2)
    pygame.draw.circle(surf, CYAN, (int(mx0 + player.x * sx), int(my0 + player.y * sy)), 3)


def draw_enemy_indicators(surf, enemies, cx, cy):
    for e in enemies:
        sx, sy = e.x - cx, e.y - cy
        if sx < 0 or sx > WIDTH or sy < 0 or sy > HEIGHT:
            ix = max(24, min(WIDTH - 24, sx))
            iy = max(80, min(HEIGHT - 80, sy))
            col = YELLOW if e.is_boss else RED
            rad = 9 if e.is_boss else 6
            pygame.draw.circle(surf, col, (int(ix), int(iy)), rad)
            pygame.draw.circle(surf, BLACK, (int(ix), int(iy)), rad, 2)


def draw_crosshair(surf, mouse_pos, player):
    mx, my = mouse_pos
    gap = int(6 + player.recoil * 12)
    col = RED if player.hitmarker_timer > 0 else WHITE
    pygame.draw.line(surf, col, (mx - gap - 6, my), (mx - gap, my), 2)
    pygame.draw.line(surf, col, (mx + gap, my), (mx + gap + 6, my), 2)
    pygame.draw.line(surf, col, (mx, my - gap - 6), (mx, my - gap), 2)
    pygame.draw.line(surf, col, (mx, my + gap), (mx, my + gap + 6), 2)
    if player.hitmarker_timer > 0:
        pygame.draw.line(surf, YELLOW, (mx - 7, my - 7), (mx + 7, my + 7), 2)
        pygame.draw.line(surf, YELLOW, (mx + 7, my - 7), (mx - 7, my + 7), 2)


def draw_skills_hud(surf, font, player):
    skills = [
        ("Z", "Overdrive (3K)", player.skills_ready["overdrive"], YELLOW, player.kill_streak, 3),
        ("X", "Shield (4K)",    player.skills_ready["shield"],    CYAN,   player.kill_streak, 4),
        ("C", "Strike (5K)",    player.skills_ready["strike"],    ORANGE, player.kill_streak, 5),
    ]
    start_x, y = 18, HEIGHT - 54
    for i, (key, label, ready, col, kills, req) in enumerate(skills):
        bx = start_x + i * 145
        bg = (30, 40, 56) if ready else (18, 22, 30)
        pygame.draw.rect(surf, bg, (bx, y, 138, 38), border_radius=6)
        pygame.draw.rect(surf, col if ready else (70, 80, 95), (bx, y, 138, 38), 2, border_radius=6)
        status = f"[{key}] READY!" if ready else f"{min(kills, req)}/{req} Kills"
        txt = font.render(f"{label}", True, col if ready else (150, 160, 175))
        sub = font.render(status, True, WHITE if ready else (110, 120, 135))
        surf.blit(txt, (bx + 8, y + 3))
        surf.blit(sub, (bx + 8, y + 19))

    web_ready = player.web_cooldown <= 0
    wbx = start_x + 3 * 145
    pygame.draw.rect(surf, (48, 18, 24) if (web_ready or player.web_active) else (18, 22, 30), (wbx, y, 138, 38), border_radius=6)
    pygame.draw.rect(surf, RED if (web_ready or player.web_active) else (70, 80, 95), (wbx, y, 138, 38), 2, border_radius=6)
    w_status = "SWINGING!" if player.web_active else ("[V/RMB] READY" if web_ready else f"CD {player.web_cooldown:.1f}s")
    surf.blit(font.render("Spider Web", True, WEB_WHITE if web_ready else (150, 160, 175)), (wbx + 8, y + 3))
    surf.blit(font.render(w_status, True, RED if web_ready else (110, 120, 135)), (wbx + 8, y + 19))

    w_cfg = WEAPONS[player.weapon]
    ammo_box = pygame.Rect(WIDTH - 245, HEIGHT - 54, 227, 38)
    pygame.draw.rect(surf, (18, 22, 30), ammo_box, border_radius=6)
    pygame.draw.rect(surf, YELLOW if player.reloading else w_cfg["color"], ammo_box, 2, border_radius=6)
    if player.reloading:
        rem = max(0.0, player.reload_timer)
        ammo_txt = f"{w_cfg['name']} | RELOAD {rem:.1f}s"
        col = YELLOW
    else:
        ammo_txt = f"{w_cfg['name']} | {player.ammo[player.weapon]}/{w_cfg['mag_size']}"
        col = WHITE
    lbl = font.render(ammo_txt, True, col)
    surf.blit(lbl, lbl.get_rect(center=ammo_box.center))


def draw_top_bars(surf, font, player, stage_index, wave, enemies_count, score, muted):
    pygame.draw.rect(surf, (12, 16, 24), (12, 10, 760, 56), border_radius=8)
    pygame.draw.rect(surf, (70, 85, 110), (12, 10, 760, 56), 1, border_radius=8)

    hud = font.render(
        f"Stage:{stage_index+1} | Wave:{wave} | Enemies:{enemies_count} | Score:{score} | Streak:{player.kill_streak} | [M] Mute:{'ON' if muted else 'OFF'}",
        True, WHITE,
    )
    surf.blit(hud, (22, 16))

    # HP bar
    hp_ratio = max(0.0, min(1.0, player.hp / max(1, player.max_hp)))
    pygame.draw.rect(surf, (40, 20, 24), (22, 42, 180, 14), border_radius=4)
    pygame.draw.rect(surf, GREEN if hp_ratio > 0.35 else RED, (22, 42, int(180 * hp_ratio), 14), border_radius=4)
    surf.blit(font.render(f"HP {int(player.hp)}/{player.max_hp}", True, WHITE), (28, 41))

    # Shield bar
    sh_ratio = max(0.0, min(1.0, player.shield / max(1, player.max_shield)))
    pygame.draw.rect(surf, (18, 28, 44), (218, 42, 180, 14), border_radius=4)
    pygame.draw.rect(surf, CYAN, (218, 42, int(180 * sh_ratio), 14), border_radius=4)
    surf.blit(font.render(f"SHD {int(player.shield)}/{player.max_shield}", True, WHITE), (224, 41))


def spawn_wave(wave, ww, wh):
    roles = ["gunner", "rusher", "sniper"]
    return [
        Enemy(random.uniform(ww * 0.35, ww - 140), random.uniform(120, wh - 180), wave,
              role=random.choice(roles), is_boss=(wave % 3 == 0 and i == 0))
        for i in range(min(10, 4 + wave))
    ]


def trigger_explosion(x, y, radius, damage, enemies, crates, barrels, particles, floating_texts, shake, sfx, player, ignore_player=False):
    shake.add(0.45)
    sfx.play("explosion")
    for _ in range(36):
        ang = random.uniform(0, math.tau)
        spd = random.uniform(90, 520)
        particles.append(Particle(x, y, math.cos(ang) * spd, math.sin(ang) * spd, random.choice([ORANGE, RED, YELLOW]), 7, 0.55))
    for e in enemies:
        d = math.hypot(e.x - x, e.y - y)
        if d <= radius:
            dmg = damage * max(0.25, 1.0 - d / radius)
            e.hp -= dmg
            e.hit_timer = 0.2
            player.hitmarker_timer = 0.14
            floating_texts.append(FloatingText(e.x, e.y - 28, f"-{int(dmg)}", ORANGE))
    for c in crates:
        if math.hypot(c.rect.centerx - x, c.rect.centery - y) <= radius:
            c.take_damage(damage)
    for b in barrels:
        if not b.exploded and math.hypot(b.rect.centerx - x, b.rect.centery - y) <= radius * 0.7:
            b.exploded = True
    if not ignore_player and math.hypot(player.x - x, player.y - y) <= radius * 0.65:
        player.take_damage(damage * 0.35)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Side-Scroller Arena Shooter")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 13, bold=True)
    hud_font = pygame.font.SysFont("arial", 18, bold=True)
    big_font = pygame.font.SysFont("arial", 42, bold=True)

    glow, shake, sfx = GlowCache(), CameraShake(), SoundBank()
    state, selected_char, selected_map = "select_char", "1", "overworld"
    stage_index = 0
    stage_timer = 0.0
    next_map_key = selected_map
    ww, wh, walls, one_ways, crates, barrels, props = parse_map(MAPS[selected_map])
    camera = Camera(ww, wh)
    player = None
    enemies, projectiles, particles, pickups, floating_texts = [], [], [], [], []
    wave = score = 0
    mouse_held = False

    def load_stage(map_key):
        nonlocal selected_map, ww, wh, walls, one_ways, crates, barrels, props, camera
        selected_map = map_key
        ww, wh, walls, one_ways, crates, barrels, props = parse_map(MAPS[selected_map])
        camera = Camera(ww, wh)
        if player:
            player.x, player.y = 140.0, 260.0
            player.vx = player.vy = 0.0
            player.web_active = False
        projectiles.clear()
        pickups.clear()
        floating_texts.clear()

    def start_game():
        nonlocal player, enemies, wave, score, stage_index, stage_timer, state
        stage_index = MAP_ORDER.index(selected_map)
        stage_timer = 0.0
        player = Player(CHARACTERS[selected_char])
        wave, score = 1, 0
        particles.clear()
        load_stage(selected_map)
        enemies = spawn_wave(wave, ww, wh)
        state = "playing"

    while True:
        dt = min(0.05, clock.tick(FPS) / 1000.0)
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEWHEEL and state == "playing" and player:
                player.switch_weapon(-1 if event.y > 0 else 1)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_held = True
                    if state == "select_char":
                        for i, k in enumerate(["1", "2", "3", "4", "5"]):
                            x, y = 150 + i * 175, 300
                            if pygame.Rect(x -                            if pygame.Rect(x - 70, y - 95, 140, 200).collidepoint(mouse_pos):
                                selected_char = k
                    elif state == "select_map":
                        for i, mk in enumerate(MAP_ORDER):
                            y = 230 + i * 105
                            if pygame.Rect(WIDTH // 2 - 250, y - 35, 500, 70).collidepoint(mouse_pos):
                                selected_map = mk
                    elif state == "playing" and player:
                        player.fire(projectiles, particles, shake, sfx)
                elif event.button == 3 and state == "playing" and player:
                    player.try_web_swing((mouse_pos[0] + camera.x, mouse_pos[1] + camera.y), walls, one_ways, enemies, particles, floating_texts, sfx)
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    mouse_held = False
                elif event.button == 3 and player:
                    player.release_web(jump_boost=False)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    sfx.muted = not sfx.muted
                if state == "select_char":
                    if event.unicode in CHARACTERS:
                        selected_char = event.unicode
                    elif event.key == pygame.K_RETURN:
                        mouse_held = False
                        state = "select_map"
                elif state == "select_map":
                    if event.key == pygame.K_1:
                        selected_map = MAP_ORDER[0]
                    elif event.key == pygame.K_2:
                        selected_map = MAP_ORDER[1]
                    elif event.key == pygame.K_3:
                        selected_map = MAP_ORDER[2]
                    elif event.key == pygame.K_RETURN:
                        mouse_held = False
                        start_game()
                elif state == "playing" and player:
                    if event.key in (pygame.K_p, pygame.K_ESCAPE):
                        mouse_held = False
                        state = "paused"
                    elif event.key in (pygame.K_w, pygame.K_UP, pygame.K_SPACE):
                        player.try_jump()
                    elif event.key == pygame.K_r:
                        player.start_reload(sfx)
                    elif event.key == pygame.K_q:
                        player.switch_weapon(-1)
                    elif event.key == pygame.K_e:
                        player.switch_weapon(1)
                    elif event.key == pygame.K_z:
                        player.use_skill_overdrive(floating_texts, sfx)
                    elif event.key == pygame.K_x:
                        player.use_skill_shield(floating_texts, sfx)
                    elif event.key == pygame.K_c:
                        player.use_skill_strike(enemies, crates, barrels, particles, floating_texts, shake, sfx)
                    elif event.key == pygame.K_v:
                        player.try_web_swing((mouse_pos[0] + camera.x, mouse_pos[1] + camera.y), walls, one_ways, enemies, particles, floating_texts, sfx)
                    elif pygame.K_1 <= event.key <= pygame.K_6:
                        idx = event.key - pygame.K_1
                        if idx < len(WEAPON_ORDER):
                            player.set_weapon(WEAPON_ORDER[idx])
                elif state == "paused" and event.key in (pygame.K_p, pygame.K_ESCAPE):
                    mouse_held = False
                    state = "playing"
                elif state in ("paused", "gameover") and event.key == pygame.K_r:
                    mouse_held = False
                    start_game()
            if event.type == pygame.KEYUP and event.key == pygame.K_v and player:
                player.release_web(jump_boost=False)

        shake.update(dt)
        ox, oy = shake.offset()
        world_surf = pygame.Surface((WIDTH, HEIGHT))

        if state == "select_char":
            world_surf.fill((22, 26, 38))
            t = big_font.render("Choose Character (1-5 or Click, Enter)", True, WHITE)
            world_surf.blit(t, t.get_rect(center=(WIDTH // 2, 80)))
            for i, k in enumerate(["1", "2", "3", "4", "5"]):
                cfg = CHARACTERS[k]
                x, y = 150 + i * 175, 300
                pygame.draw.rect(world_surf, cfg["color"] if k == selected_char else (60, 70, 90), (x - 70, y - 95, 140, 200), 3 if k == selected_char else 1, border_radius=10)
                draw_side_character(world_surf, x, y + 2, 0, cfg["color"], WHITE, 0, 1.35, False, True, False, True, cfg["default_weapon"])
                lbl = hud_font.render(f"{k}. {cfg['name']}", True, WHITE)
                world_surf.blit(lbl, lbl.get_rect(center=(x, y + 66)))
                stats = font.render(f"HP:{cfg['max_hp']} SPD:{cfg['speed']}", True, (185, 195, 210))
                world_surf.blit(stats, stats.get_rect(center=(x, y + 88)))

        elif state == "select_map":
            world_surf.fill((22, 26, 38))
            t = big_font.render("Choose Starting Stage (1-3 or Click, Enter)", True, WHITE)
            world_surf.blit(t, t.get_rect(center=(WIDTH // 2, 110)))
            for i, mk in enumerate(MAP_ORDER):
                m = MAPS[mk]
                y = 230 + i * 105
                pygame.draw.rect(world_surf, m["wall_top"] if mk == selected_map else (80, 90, 110), (WIDTH // 2 - 250, y - 35, 500, 70), 3, border_radius=8)
                lbl = hud_font.render(f"{i+1}. {m['name']}", True, WHITE)
                world_surf.blit(lbl, lbl.get_rect(center=(WIDTH // 2, y)))

        elif state in ("playing", "stage_clear", "paused"):
            extra_rects = [c.rect for c in crates if not c.destroyed] + [b.rect for b in barrels if not b.exploded]
            if state == "playing":
                keys = pygame.key.get_pressed()
                firing = mouse_held or pygame.mouse.get_pressed()[0] or keys[pygame.K_f] or keys[pygame.K_j]
                player.update(dt, keys, (mouse_pos[0] + camera.x, mouse_pos[1] + camera.y), firing, walls, one_ways, extra_rects, projectiles, particles, shake, ww, wh, sfx)
                camera.update(dt, player.x, player.y)

                for c in crates:
                    c.update(dt)
                for b in barrels:
                    b.update(dt)
                    if b.exploded:
                        trigger_explosion(b.rect.centerx, b.rect.centery, 165, 130, enemies, crates, barrels, particles, floating_texts, shake, sfx, player)
                crates = [c for c in crates if not c.destroyed]
                barrels = [b for b in barrels if not b.exploded]

                for e in enemies[:]:
                    e.update(dt, player, walls, one_ways, extra_rects, projectiles, ww, wh)
                    if e.hp <= 0:
                        score += 250 if e.is_boss else 100
                        player.add_kill(floating_texts, sfx)
                        for _ in range(14):
                            ang = random.uniform(0, math.tau)
                            spd = random.uniform(70, 260)
                            particles.append(Particle(e.x, e.y, math.cos(ang) * spd, math.sin(ang) * spd, e.color, 5, 0.45))
                        if random.random() < (0.85 if e.is_boss else 0.35):
                            pickups.append(Pickup(e.x, e.y, random.choice(["hp", "shield"])))
                        enemies.remove(e)

                for p in projectiles[:]:
                    p.update(dt)
                    if p.life <= 0 or point_hits_wall(p.x, p.y, p.radius, walls):
                        projectiles.remove(p)
                        continue
                    hit_obj = False
                    for c in crates:
                        if c.rect.collidepoint(p.x, p.y):
                            c.take_damage(p.damage)
                            hit_obj = True
                            break
                    if not hit_obj:
                        for b in barrels:
                            if b.rect.collidepoint(p.x, p.y):
                                b.take_damage(p.damage)
                                hit_obj = True
                                break
                    if hit_obj and p.pierce <= 0:
                        projectiles.remove(p)
                        continue
                    if p.from_player:
                        removed = False
                        for e in enemies:
                            hit_key = getattr(e, "uid", id(e))
                            if hit_key in p.hit_ids:
                                continue
                            if math.hypot(p.x - e.x, p.y - e.y) <= e.radius + p.radius:
                                e.hp -= p.damage
                                e.hit_timer = 0.12
                                player.hitmarker_timer = 0.12
                                sfx.play("hit")
                                floating_texts.append(FloatingText(e.x, e.y - 26, f"-{int(p.damage)}", YELLOW))
                                p.hit_ids.add(hit_key)
                                if p.pierce > 0:
                                    p.pierce -= 1
                                else:
                                    projectiles.remove(p)
                                    removed = True
                                    break
                        if removed:
                            continue
                    else:
                        if math.hypot(p.x - player.x, p.y - player.y) <= player.radius + p.radius:
                            player.take_damage(p.damage)
                            shake.add(0.25)
                            projectiles.remove(p)
                            if player.hp <= 0:
                                mouse_held = False
                                sfx.play("gameover")
                                state = "gameover"

                for pk in pickups[:]:
                    pk.update(dt, walls, one_ways, ww, wh)
                    if pk.life <= 0:
                        pickups.remove(pk)
                        continue
                    if math.hypot(pk.x - player.x, pk.y - player.y) <= pk.radius + player.radius + 8:
                        sfx.play("pickup")
                        if pk.kind == "hp":
                            player.hp = min(player.max_hp, player.hp + 30)
                        else:
                            player.shield = min(player.max_shield, player.shield + 40)
                        pickups.remove(pk)

                if not enemies and state == "playing":
                    score += 300 * wave
                    player.hp = min(player.max_hp, player.hp + 25)
                    if wave % WAVES_PER_STAGE == 0:
                        stage_index += 1
                        next_map_key = MAP_ORDER[stage_index % len(MAP_ORDER)]
                        stage_timer = STAGE_TRANSITION_DURATION
                        mouse_held = False
                        sfx.play("level_up")
                        state = "stage_clear"
                    else:
                        wave += 1
                        sfx.play("wave_clear")
                        enemies = spawn_wave(wave, ww, wh)

                for pt in particles[:]:
                    pt.update(dt)
                    if pt.life <= 0:
                        particles.remove(pt)
                for ft in floating_texts[:]:
                    ft.update(dt)
                    if ft.life <= 0:
                        floating_texts.remove(ft)

            elif state == "stage_clear":
                stage_timer -= dt
                for pt in particles[:]:
                    pt.update(dt)
                    if pt.life <= 0:
                        particles.remove(pt)
                if stage_timer <= 0:
                    wave += 1
                    load_stage(next_map_key)
                    enemies = spawn_wave(wave, ww, wh)
                    state = "playing"

            draw_map(world_surf, MAPS[selected_map], walls, one_ways, props, camera.x, camera.y)
            for c in crates:
                c.draw(world_surf, camera.x, camera.y)
            for b in barrels:
                b.draw(world_surf, camera.x, camera.y)
            for pk in pickups:
                pk.draw(world_surf, glow, camera.x, camera.y)
            player.draw(world_surf, glow, font, camera.x, camera.y)
            for e in enemies:
                e.draw(world_surf, glow, camera.x, camera.y)
            for p in projectiles:
                p.draw(world_surf, glow, camera.x, camera.y)
            for pt in particles:
                pt.draw(world_surf, camera.x, camera.y)
            for ft in floating_texts:
                ft.draw(world_surf, font, camera.x, camera.y)

            draw_enemy_indicators(world_surf, enemies, camera.x, camera.y)
            draw_top_bars(world_surf, font, player, stage_index, wave, len(enemies), score, sfx.muted)
            draw_skills_hud(world_surf, font, player)
            draw_minimap(world_surf, ww, wh, walls, player, enemies, camera.x, camera.y)
            if state == "playing":
                draw_crosshair(world_surf, mouse_pos, player)

            if state == "stage_clear":
                overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                overlay.fill((10, 14, 24, 155))
                world_surf.blit(overlay, (0, 0))
                t1 = big_font.render("STAGE CLEAR!", True, GREEN)
                t2 = hud_font.render(f"Next: {MAPS[next_map_key]['name']}", True, WHITE)
                t3 = hud_font.render(f"Deploying in {max(0.0, stage_timer):.1f}s", True, YELLOW)
                world_surf.blit(t1, t1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 45)))
                world_surf.blit(t2, t2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 5)))
                world_surf.blit(t3, t3.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 42)))

            if state == "paused":
                p1 = big_font.render("PAUSED", True, YELLOW)
                p2 = hud_font.render("P / ESC: Resume   |   R: Restart   |   M: Mute", True, WHITE)
                world_surf.blit(p1, p1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 15)))
                world_surf.blit(p2, p2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))

        elif state == "gameover":
            world_surf.fill((28, 14, 18))
            t1 = big_font.render("GAME OVER", True, RED)
            t2 = hud_font.render(f"Score: {score} | Wave: {wave} | Press R to Restart", True, WHITE)
            world_surf.blit(t1, t1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
            world_surf.blit(t2, t2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))

        screen.fill(BLACK)
        screen.blit(world_surf, (ox, oy))
        pygame.display.flip()


if __name__ == "__main__":
    main()
