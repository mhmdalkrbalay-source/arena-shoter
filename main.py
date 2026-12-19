import json
import math
import os
import random
import sys
import pygame

WIDTH, HEIGHT = 1280, 760
TILE_SIZE = 54

GRAVITY = 1220.0
JUMP_VELOCITY = -640.0
MAX_FALL_SPEED = 900.0

FPS_OPTIONS = [30, 60, 140, 200, 240]
GRAPHICS_MODES = ["Very Low", "Low", "Medium", "High", "Ultra"]
GRAPHICS_CFG = {
    "Very Low": {"glow": False, "glow_int": 0.0,  "shadows": False, "shadow_alpha": 0,   "particles": 0.2,  "grid_step": 3, "tracers": False},
    "Low":      {"glow": False, "glow_int": 0.0,  "shadows": True,  "shadow_alpha": 55,  "particles": 0.4,  "grid_step": 2, "tracers": False},
    "Medium":   {"glow": True,  "glow_int": 0.35, "shadows": True,  "shadow_alpha": 85,  "particles": 0.7,  "grid_step": 1, "tracers": True},
    "High":     {"glow": True,  "glow_int": 0.55, "shadows": True,  "shadow_alpha": 115, "particles": 1.0,  "grid_step": 1, "tracers": True},
    "Ultra":    {"glow": True,  "glow_int": 0.75, "shadows": True,  "shadow_alpha": 135, "particles": 1.35, "grid_step": 1, "tracers": True},
}

BUTTON_SCALES = [0.80, 0.95, 1.00, 1.15, 1.35, 1.55]
BUTTON_LAYOUTS = ["Default", "Wide", "Compact", "Split"]

HAIR_STYLES = ["Spiky", "Crew", "Mohawk", "Short"]
BROW_STYLES = ["Angry", "Focus", "Calm", "Raised"]
TINT_STYLES = ["Default", "Crimson", "Gold", "Neon"]

WHITE = (240, 244, 248)
BLACK = (18, 22, 30)
RED = (235, 72, 72)
ORANGE = (255, 155, 50)
CYAN = (60, 220, 255)
GREEN = (75, 225, 130)
YELLOW = (250, 215, 70)
PURPLE = (180, 95, 255)
PINK = (255, 110, 180)
GRAY = (115, 125, 142)
WEB_WHITE = (235, 242, 250)
WEB_SHADOW = (145, 165, 190)
SKIN = (242, 198, 160)
SKIN_DARK = (188, 142, 112)
GUN_DARK = (30, 34, 42)
VEST_OLIVE = (88, 102, 72)
VEST_DARK = (54, 63, 45)
HELMET_CAMO = (98, 112, 82)

SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save_progress.json")

WEAPONS = {
    "rifle":   {"name": "Rifle",   "fire_rate": 0.16, "damage": 22,  "speed": 780,  "pellets": 1, "spread": 0.01, "radius": 13, "color": CYAN,   "shake": 3.5,  "mag_size": 30, "reload_time": 1.25},
    "shotgun": {"name": "Shotgun", "fire_rate": 0.50, "damage": 16,  "speed": 670,  "pellets": 5, "spread": 0.28, "radius": 12, "color": ORANGE, "shake": 9.0,  "mag_size": 8,  "reload_time": 1.65},
    "sniper":  {"name": "Sniper",  "fire_rate": 0.72, "damage": 78,  "speed": 1300, "pellets": 1, "spread": 0.0,  "radius": 16, "color": YELLOW, "shake": 11.0, "mag_size": 6,  "reload_time": 1.90},
    "plasma":  {"name": "Plasma",  "fire_rate": 0.22, "damage": 30,  "speed": 720,  "pellets": 1, "spread": 0.04, "radius": 22, "color": PURPLE, "shake": 5.0,  "mag_size": 20, "reload_time": 1.40},
    "smg":     {"name": "SMG",     "fire_rate": 0.08, "damage": 12,  "speed": 820,  "pellets": 1, "spread": 0.12, "radius": 11, "color": PINK,   "shake": 2.2,  "mag_size": 40, "reload_time": 1.05},
    "railgun": {"name": "Railgun", "fire_rate": 1.10, "damage": 140, "speed": 1820, "pellets": 1, "spread": 0.0,  "radius": 19, "color": GREEN,  "shake": 14.0, "mag_size": 4,  "reload_time": 2.20},
}
WEAPON_ORDER = ["rifle", "shotgun", "sniper", "plasma", "smg", "railgun"]

STAGE_THEMES = [
    ("Overworld Outpost",     (88, 146, 248),  (70, 122, 212),  (186, 76, 24),   (244, 150, 58),  (215, 195, 120)),
    ("Subterranean Bunker",   (18, 24, 44),    (42, 58, 98),    (42, 122, 205),  (112, 205, 255), (90, 215, 245)),
    ("Fortress Citadel",       (24, 18, 26),    (72, 54, 76),    (122, 128, 144), (212, 218, 232), (235, 110, 75)),
    ("Scorched Foundry",       (54, 20, 16),    (96, 38, 28),    (155, 58, 28),   (255, 125, 45),  (255, 200, 90)),
    ("Frozen Relay",          (26, 52, 78),    (56, 92, 126),   (96, 152, 196),  (195, 238, 255), (160, 225, 255)),
    ("Toxic Refinery",        (20, 42, 28),    (38, 78, 52),    (58, 120, 72),   (110, 235, 120), (165, 255, 140)),
    ("Neon Docks",            (16, 16, 38),    (48, 36, 92),    (88, 44, 148),   (240, 80, 200),  (70, 245, 255)),
    ("Sandstorm Ruins",       (122, 92, 56),   (152, 118, 74),  (138, 96, 52),   (228, 185, 118), (255, 228, 165)),
    ("Obsidian Vault",        (12, 12, 16),    (36, 36, 48),    (62, 62, 78),    (175, 120, 255), (255, 95, 120)),
    ("Final Core Citadel",    (38, 10, 24),    (86, 22, 48),    (140, 28, 58),   (255, 70, 95),   (255, 225, 110)),
]

STAGE_COIN_REWARDS = [150, 200, 250, 300, 350, 400, 450, 500, 600, 850]


def build_stage_layout(stage_num):
    rows = 28
    cols = 56
    grid = [["." for _ in range(cols)] for _ in range(rows)]
    for c in range(cols):
        grid[0][c] = "#"
        grid[rows - 1][c] = "#"
    for r in range(rows):
        grid[r][0] = "#"
        grid[r][cols - 1] = "#"

    pattern = stage_num % 5
    if pattern == 1:
        for pr, span in [(22, 10), (18, 12), (14, 14), (10, 12), (6, 10)]:
            start = (cols - span) // 2
            for c in range(start, start + span):
                grid[pr][c] = "=" if pr in (18, 10) else "#"
        for c in range(6, 16):
            grid[20][c] = "="
        for c in range(cols - 16, cols - 6):
            grid[20][c] = "="
    elif pattern == 2:
        for col_x in (14, 28, 42):
            for r in range(18, rows - 1):
                grid[r][col_x] = "#"
            grid[22][col_x] = "."
        for c in range(5, cols - 5, 14):
            for x in range(c, min(cols - 3, c + 8)):
                grid[13][x] = "="
                grid[7][x] = "="
    elif pattern == 3:
        for c in range(4, 24):
            grid[21][c] = "#"
        for c in range(32, 52):
            grid[21][c] = "#"
        for c in range(14, 42):
            grid[15][c] = "="
        for r in range(8, 15):
            grid[r][27] = "#"
        for c in range(6, 20):
            grid[8][c] = "="
        for c in range(36, 50):
            grid[8][c] = "="
    elif pattern == 4:
        for r in range(12, 24):
            grid[r][10] = "#"
            grid[r][cols - 11] = "#"
        for c in range(18, 38):
            grid[19][c] = "="
            grid[11][c] = "="
    else:
        for pr in (23, 18, 13, 8):
            for seg in range(3):
                s = 5 + seg * 16 + (pr % 3)
                for c in range(s, min(cols - 4, s + 9)):
                    grid[pr][c] = "#" if seg == 1 else "="

    rng = random.Random(2026 + stage_num * 131)
    for _ in range(5 + stage_num):
        r = rng.choice([7, 12, 17, 22, 26])
        c = rng.randint(6, cols - 6)
        if grid[r][c] == ".":
            grid[r][c] = "B"
    for _ in range(5 + (stage_num % 4)):
        r = rng.choice([7, 12, 17, 22, 26])
        c = rng.randint(6, cols - 6)
        if grid[r][c] == ".":
            grid[r][c] = "C"

    return ["".join(row) for row in grid]


STAGE_CONFIGS = []
for idx, (title, bg, grid_c, wall_c, wall_t, prop_c) in enumerate(STAGE_THEMES, start=1):
    unlocked_weapons = WEAPON_ORDER[: min(len(WEAPON_ORDER), 1 + idx // 2)]
    enemy_roles = ["gunner", "rusher"]
    if idx >= 2:
        enemy_roles.append("sniper")
    if idx >= 4:
        enemy_roles.append("heavy")
    if idx >= 6:
        enemy_roles.append("stalker")
    if idx >= 8:
        enemy_roles.append("juggernaut")

    STAGE_CONFIGS.append({
        "stage": idx,
        "name": f"Stage {idx}: {title}",
        "bg_color": bg,
        "grid_color": grid_c,
        "wall_color": wall_c,
        "wall_top": wall_t,
        "prop_color": prop_c,
        "layout": build_stage_layout(idx),
        "hp_mult": 1.0 + (idx - 1) * 0.24,
        "speed_mult": 1.0 + (idx - 1) * 0.05,
        "dmg_mult": 1.0 + (idx - 1) * 0.14,
        "enemy_count": min(16, 6 + idx),
        "enemy_roles": enemy_roles,
        "weapons": unlocked_weapons,
        "coin_reward": STAGE_COIN_REWARDS[idx - 1],
    })

MAP_ORDER = [f"stage_{i}" for i in range(1, 11)]
MAPS = {f"stage_{cfg['stage']}": cfg for cfg in STAGE_CONFIGS}
WAVES_PER_STAGE = 2
STAGE_TRANSITION_DURATION = 3.2

CHARACTERS = {
    "1": {"name": "Vanguard", "cost": 0,    "color": CYAN,   "speed": 325, "max_hp": 120, "fire_rate_mult": 1.0,  "damage_mult": 1.0,  "default_weapon": "rifle"},
    "2": {"name": "Titan",    "cost": 700,  "color": YELLOW, "speed": 250, "max_hp": 200, "fire_rate_mult": 1.12, "damage_mult": 1.25, "default_weapon": "shotgun"},
    "3": {"name": "Striker",  "cost": 1000, "color": PURPLE, "speed": 385, "max_hp": 90,  "fire_rate_mult": 0.78, "damage_mult": 0.92, "default_weapon": "smg"},
    "4": {"name": "Phantom",  "cost": 1250, "color": PINK,   "speed": 370, "max_hp": 105, "fire_rate_mult": 0.88, "damage_mult": 1.15, "default_weapon": "sniper"},
    "5": {"name": "Bastion",  "cost": 1450, "color": GREEN,  "speed": 230, "max_hp": 240, "fire_rate_mult": 1.05, "damage_mult": 1.15, "default_weapon": "railgun"},
}


def load_progress():
    default = {
        "coins": 0,
        "unlocked_stage": 1,
        "owned_chars": ["1"],
        "selected_char": "1",
        "fps": 60,
        "graphics": "High",
        "btn_scale": 1.0,
        "btn_layout": "Default",
        "hair_style": "Spiky",
        "brow_style": "Angry",
        "tint_style": "Default",
    }
    try:
        if os.path.exists(SAVE_FILE):
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            coins = max(0, int(data.get("coins", 0)))
            unlocked_stage = max(1, min(10, int(data.get("unlocked_stage", 1))))
            owned = [k for k in data.get("owned_chars", ["1"]) if k in CHARACTERS]
            if "1" not in owned:
                owned.insert(0, "1")
            selected = data.get("selected_char", "1")
            if selected not in owned:
                selected = "1"
            fps = data.get("fps", 60)
            if fps not in FPS_OPTIONS:
                fps = 60
            graphics = data.get("graphics", "High")
            if graphics not in GRAPHICS_MODES:
                graphics = "High"
            btn_scale = float(data.get("btn_scale", 1.0))
            if btn_scale not in BUTTON_SCALES:
                btn_scale = 1.0
            btn_layout = data.get("btn_layout", "Default")
            if btn_layout not in BUTTON_LAYOUTS:
                btn_layout = "Default"
            hair_style = data.get("hair_style", "Spiky")
            if hair_style not in HAIR_STYLES:
                hair_style = "Spiky"
            brow_style = data.get("brow_style", "Angry")
            if brow_style not in BROW_STYLES:
                brow_style = "Angry"
            tint_style = data.get("tint_style", "Default")
            if tint_style not in TINT_STYLES:
                tint_style = "Default"
            return {
                "coins": coins,
                "unlocked_stage": unlocked_stage,
                "owned_chars": owned,
                "selected_char": selected,
                "fps": fps,
                "graphics": graphics,
                "btn_scale": btn_scale,
                "btn_layout": btn_layout,
                "hair_style": hair_style,
                "brow_style": brow_style,
                "tint_style": tint_style,
            }
    except Exception:
        pass
    return default


def save_progress(progress):
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(progress, f, indent=2)
    except Exception:
        pass


def darken(color, factor=0.55):
    return tuple(max(0, min(255, int(c * factor))) for c in color)


def apply_tint(color, tint_style):
    if tint_style == "Crimson":
        return (min(255, int(color[0] * 0.6 + 110)), int(color[1] * 0.35), int(color[2] * 0.35))
    if tint_style == "Gold":
        return (min(255, int(color[0] * 0.6 + 105)), min(255, int(color[1] * 0.6 + 85)), int(color[2] * 0.35))
    if tint_style == "Neon":
        return (min(255, int(color[0] * 0.4 + 140)), min(255, int(color[1] * 0.6 + 80)), 255)
    return color


def draw_skill_icon(surf, kind, cx, cy, color, size=18):
    r = max(6, size // 2)
    if kind == "overdrive":
        pts = [
            (cx + r * 0.2, cy - r),
            (cx - r * 0.65, cy + r * 0.05),
            (cx - r * 0.05, cy + r * 0.05),
            (cx - r * 0.25, cy + r),
            (cx + r * 0.7, cy - r * 0.1),
            (cx + r * 0.05, cy - r * 0.1),
        ]
        pygame.draw.polygon(surf, color, [(int(x), int(y)) for x, y in pts])
    elif kind == "heal":
        draw_heart(surf, cx, cy + 1, size + 4, color)
    elif kind == "strike":
        pts = []
        for i in range(10):
            ang = -math.pi * 0.5 + i * (math.pi / 5)
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((int(cx + math.cos(ang) * rad), int(cy + math.sin(ang) * rad)))
        pygame.draw.polygon(surf, color, pts)


def get_display_surface():
    info = pygame.display.Info()
    dw = info.current_w if info.current_w > 0 else WIDTH
    dh = info.current_h if info.current_h > 0 else HEIGHT
    flags = pygame.RESIZABLE
    try:
        surf = pygame.display.set_mode((dw, dh), flags)
    except Exception:
        surf = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
    return surf, surf.get_width(), surf.get_height()


class TouchButton:
    def __init__(self, action, base_rect, label, color=WHITE, hold=True, icon=None):
        self.action = action
        self.base_rect = pygame.Rect(base_rect)
        self.rect = pygame.Rect(base_rect)
        self.label = label
        self.color = color
        self.hold = hold
        self.icon = icon
        self.active_fingers = set()
        self.override_label = None

    def apply_transform(self, scale=1.0, offset=(0, 0)):
        cx, cy = self.base_rect.center
        nw = max(46, int(self.base_rect.width * scale))
        nh = max(38, int(self.base_rect.height * scale))
        nx = int(cx + offset[0] - nw // 2)
        ny = int(cy + offset[1] - nh // 2)
        nx = max(8, min(WIDTH - nw - 8, nx))
        ny = max(8, min(HEIGHT - nh - 8, ny))
        self.rect = pygame.Rect(nx, ny, nw, nh)

    @property
    def pressed(self):
        return len(self.active_fingers) > 0

    def draw(self, surf, font):
        is_on = self.pressed
        panel = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        bg = (*darken(self.color, 0.35), 165) if is_on else (18, 24, 38, 128)
        pygame.draw.rect(panel, bg, (0, 0, self.rect.width, self.rect.height), border_radius=16)
        pygame.draw.rect(panel, (*self.color, 240 if is_on else 170), (0, 0, self.rect.width, self.rect.height), 3, border_radius=16)
        surf.blit(panel, self.rect.topleft)

        text = self.override_label if self.override_label else self.label
        col = WHITE if is_on else self.color
        if self.icon:
            if text:
                draw_skill_icon(surf, self.icon, self.rect.left + 26, self.rect.centery, col, 20)
                lbl = font.render(text, True, col)
                surf.blit(lbl, lbl.get_rect(midleft=(self.rect.left + 44, self.rect.centery)))
            else:
                draw_skill_icon(surf, self.icon, self.rect.centerx, self.rect.centery, col, 24)
        else:
            lbl = font.render(text, True, col)
            surf.blit(lbl, lbl.get_rect(center=self.rect.center))


class VirtualJoystick:
    def __init__(self, center, radius=74, knob_radius=30, color=ORANGE, deadzone=0.20, fire_threshold=0.35):
        self.base_center = (float(center[0]), float(center[1]))
        self.center = (float(center[0]), float(center[1]))
        self.base_radius = float(radius)
        self.radius = float(radius)
        self.knob_radius = float(knob_radius)
        self.color = color
        self.deadzone = deadzone
        self.fire_threshold = fire_threshold
        self.active_finger = None
        self.knob_offset = (0.0, 0.0)
        self.angle = 0.0
        self.magnitude = 0.0

    def apply_transform(self, scale=1.0, offset=(0, 0)):
        self.center = (
            max(90.0, min(WIDTH - 90.0, self.base_center[0] + offset[0])),
            max(90.0, min(HEIGHT - 90.0, self.base_center[1] + offset[1])),
        )
        self.radius = max(46.0, self.base_radius * scale)
        self.knob_radius = max(18.0, self.radius * 0.40)

    @property
    def active(self):
        return self.active_finger is not None

    @property
    def wants_fire(self):
        return self.active and self.magnitude >= self.fire_threshold

    def contains(self, pos):
        return math.hypot(pos[0] - self.center[0], pos[1] - self.center[1]) <= self.radius + 22

    def press(self, finger_id, pos):
        if self.active_finger is not None or not self.contains(pos):
            return False
        self.active_finger = finger_id
        self.move(finger_id, pos)
        return True

    def move(self, finger_id, pos):
        if self.active_finger != finger_id:
            return False
        dx = pos[0] - self.center[0]
        dy = pos[1] - self.center[1]
        dist = math.hypot(dx, dy)
        if dist > 1e-4:
            self.angle = math.atan2(dy, dx)
        clamped = min(self.radius, dist)
        self.magnitude = clamped / self.radius
        if self.magnitude < self.deadzone:
            self.knob_offset = (0.0, 0.0)
            self.magnitude = 0.0
        else:
            self.knob_offset = (math.cos(self.angle) * clamped, math.sin(self.angle) * clamped)
        return True

    def release(self, finger_id):
        if self.active_finger == finger_id:
            self.active_finger = None
            self.knob_offset = (0.0, 0.0)
            self.magnitude = 0.0
            return True
        return False

    def draw(self, surf, font):
        cx, cy = int(self.center[0]), int(self.center[1])
        r = int(self.radius)
        panel = pygame.Surface((r * 2 + 16, r * 2 + 16), pygame.SRCALPHA)
        pc = r + 8
        pygame.draw.circle(panel, (16, 22, 36, 135 if self.active else 105), (pc, pc), r)
        pygame.draw.circle(panel, (*self.color, 235 if self.active else 170), (pc, pc), r, 3)

        if self.active:
            tx = pc + int(math.cos(self.angle) * (r - 10))
            ty = pc + int(math.sin(self.angle) * (r - 10))
            pygame.draw.line(panel, (*self.color, 225), (pc, pc), (tx, ty), 4)
            pygame.draw.circle(panel, (*WHITE, 235), (tx, ty), 6)

        kx = pc + int(self.knob_offset[0])
        ky = pc + int(self.knob_offset[1])
        pygame.draw.circle(panel, (*darken(self.color, 0.45), 220 if self.active else 175), (kx, ky), int(self.knob_radius))
        pygame.draw.circle(panel, (*WHITE, 245), (kx, ky), int(self.knob_radius), 3)
        surf.blit(panel, (cx - pc, cy - pc))

        lbl = font.render("AIM", True, WHITE if self.active else self.color)
        surf.blit(lbl, lbl.get_rect(center=(cx, cy - r - 14)))


class SoundBank:
    def __init__(self):
        self.enabled = False
        self.sounds = {}
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=1024)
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
        if self.enabled and name in self.sounds:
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
    def __init__(self, x, y, kind="hp"):
        self.x, self.y, self.kind = x, y, "hp"
        self.vy = -160.0
        self.radius = 12
        self.life = 18.0
        self.t = random.uniform(0, math.tau)

    def update(self, dt, walls, one_ways, ww, wh):
        self.life -= dt
        self.t += dt * 5
        self.vy = min(MAX_FALL_SPEED, self.vy + GRAVITY * 0.6 * dt)
        self.x, self.y, _, self.vy, _ = move_body_side_scroller(
            self.x, self.y, 0, self.vy, self.radius, dt, walls, one_ways, False, ww, wh
        )

    def draw(self, surf, glow, gcfg, cx, cy):
        bob = math.sin(self.t) * 3
        sx, sy = self.x - cx, self.y - cy + bob
        if gcfg["glow"]:
            glow.draw_glow(surf, sx, sy, GREEN, 22, gcfg["glow_int"])
        draw_heart(surf, sx, sy, 12, RED)


class StrikeZone:
    def __init__(self, x, y, duration=60.0):
        self.x, self.y = x, y
        self.radius = 300
        self.timer = duration
        self.tick_cd = 0.0

    def update(self, dt, enemies, crates, barrels, particles, floating_texts, shake, sfx, player, gcfg):
        self.timer -= dt
        self.tick_cd -= dt
        if self.tick_cd <= 0:
            self.tick_cd = 1.2
            trigger_explosion(self.x, self.y, self.radius, 85, enemies, crates, barrels, particles, floating_texts, shake, sfx, player, ignore_player=True, gcfg=gcfg)

    def draw(self, surf, cx, cy):
        if self.timer > 0:
            sx, sy = int(self.x - cx), int(self.y - cy)
            pygame.draw.circle(surf, ORANGE, (sx, sy), self.radius, 3)


class GlowCache:
    def __init__(self):
        self._cache = {}

    def get(self, color, radius, intensity=0.5):
        key = (color, int(radius), round(intensity, 2))
        if key in self._cache:
            return self._cache[key]
        r = max(4, int(radius))
        surf = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(surf, (*color, max(12, min(140, int(65 * intensity)))), (r, r), r)
        self._cache[key] = surf
        return surf

    def draw_glow(self, surf, x, y, color, radius, intensity=0.5):
        if intensity <= 0:
            return
        sp = self.get(color, radius, intensity)
        surf.blit(sp, (int(x - sp.get_width() // 2), int(y - sp.get_height() // 2)))


def draw_heart(surf, cx, cy, size, color):
    r = max(4, int(size * 0.34))
    pygame.draw.circle(surf, color, (int(cx - r * 0.85), int(cy - r * 0.35)), r)
    pygame.draw.circle(surf, color, (int(cx + r * 0.85), int(cy - r * 0.35)), r)
    pygame.draw.polygon(surf, color, [
        (int(cx - r * 1.75), int(cy - r * 0.1)),
        (int(cx + r * 1.75), int(cy - r * 0.1)),
        (int(cx), int(cy + r * 1.85)),
    ])


def parse_map(map_cfg):
    layout = map_cfg["layout"]
    wh = len(layout) * TILE_SIZE
    ww = max(len(r) for r in layout) * TILE_SIZE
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
            elif ch == "." and r == len(layout) - 2 and c % 7 == 3:
                props.append((x + TILE_SIZE // 2, y + TILE_SIZE))
    return ww, wh, walls, one_ways, crates, barrels, props


def place_player_on_spawn_crate(player, walls, one_ways, crates, wh):
    spawn_x = 180.0
    ground_y = find_ground_y(spawn_x, 120.0, walls, one_ways, wh)
    crate_top = ground_y - (TILE_SIZE - 12)
    crate_left = int(spawn_x - (TILE_SIZE - 12) // 2)
    spawn_crate = Crate(crate_left - 6, crate_top - 6)
    spawn_crate.hp = 999999
    crates[:] = [c for c in crates if not c.rect.colliderect(spawn_crate.rect)]
    crates.append(spawn_crate)
    player.x = spawn_x
    player.y = spawn_crate.rect.top - player.radius
    player.vx = player.vy = 0.0
    player.on_ground = True
    player.jumps_left = 2


def spawn_random_crate(ww, wh, walls, one_ways, crates, barrels, player):
    for _ in range(35):
        tx = random.randint(3, (ww // TILE_SIZE) - 4) * TILE_SIZE
        ty = random.randint(4, (wh // TILE_SIZE) - 3) * TILE_SIZE
        rect = pygame.Rect(tx + 6, ty + 6, TILE_SIZE - 12, TILE_SIZE - 12)
        if any(rect.colliderect(w) for w in walls):
            continue
        if any(rect.colliderect(c.rect) for c in crates):
            continue
        if any(rect.colliderect(b.rect) for b in barrels):
            continue
        if player and math.hypot(rect.centerx - player.x, rect.centery - player.y) < 120:
            continue
        crates.append(Crate(tx, ty))
        return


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


def segment_hits_rect(x1, y1, x2, y2, rect):
    if rect.collidepoint(x1, y1) or rect.collidepoint(x2, y2):
        return True
    steps = 6
    for i in range(1, steps):
        t = i / steps
        if rect.collidepoint(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t):
            return True
    return False


def has_line_of_sight(x1, y1, x2, y2, walls, steps=14):
    for i in range(1, steps):
        t = i / steps
        if any(w.collidepoint(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t) for w in walls):
            return False
    return True


def find_ground_y(x, y, walls, one_ways, wh):
    best = wh
    for w in walls:
        if w.left <= x <= w.right and w.top >= y:
            best = min(best, w.top)
    for p in one_ways:
        if p.left <= x <= p.right and p.top >= y:
            best = min(best, p.top)
    return best


def find_anchor_point(x1, y1, aim_x, aim_y, walls, one_ways, max_dist=560):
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
    return (x1 + math.cos(ang) * min(max_dist, 340), y1 + math.sin(ang) * min(max_dist, 340)), False


def draw_weapon_shape(surf, x, y, angle, weapon_key, scale=1.0, recoil=0.0, flash=False, reload_ratio=0.0):
    accent = WHITE if flash else WEAPONS[weapon_key]["color"]
    w_surf = pygame.Surface((64, 28), pygame.SRCALPHA)
    pygame.draw.rect(w_surf, GUN_DARK, (8, 10, 32, 8), border_radius=2)
    pygame.draw.rect(w_surf, accent, (22, 12, 16, 4))
    if reload_ratio > 0.0:
        pygame.draw.rect(w_surf, YELLOW, (16, 19, int(14 * reload_ratio), 4), border_radius=1)
    if scale != 1.0:
        w_surf = pygame.transform.smoothscale(w_surf, (max(1, int(64 * scale)), max(1, int(28 * scale))))
    draw_angle = angle + (math.sin(reload_ratio * math.pi) * 0.72 if reload_ratio > 0 else 0.0)
    rot = pygame.transform.rotate(w_surf, -math.degrees(draw_angle))
    rx = x - math.cos(draw_angle) * recoil * 8
    ry = y - math.sin(draw_angle) * recoil * 8 + (math.sin(reload_ratio * math.pi) * 7.0 * scale)
    surf.blit(rot, rot.get_rect(center=(int(rx), int(ry))))


def draw_ground_shadow(surf, x, y, ground_y, radius, cx, cy, alpha=100):
    if alpha <= 0:
        return
    dist = max(0.0, ground_y - (y + radius))
    if dist > 280:
        return
    factor = max(0.25, 1.0 - dist / 280.0)
    sw = max(8, int(radius * 2.2 * factor))
    sh = max(4, int(9 * factor))
    sh_surf = pygame.Surface((sw, sh), pygame.SRCALPHA)
    pygame.draw.ellipse(sh_surf, (0, 0, 0, int(alpha * factor)), (0, 0, sw, sh))
    surf.blit(sh_surf, (int(x - cx - sw // 2), int(ground_y - cy - sh // 2)))


def draw_hair_style(surf, hx, hy, hr, facing, hair_style, hair_color, scale):
    if hair_style == "Spiky":
        pts = [
            (hx - 10 * scale, hy - 5 * scale),
            (hx - 13 * scale, hy - 18 * scale),
            (hx - 4 * scale, hy - 11 * scale),
            (hx + facing * 1 * scale, hy - 23 * scale),
            (hx + 6 * scale, hy - 11 * scale),
            (hx + 12 * scale, hy - 16 * scale),
        ]
        pygame.draw.polygon(surf, hair_color, [(int(px), int(py)) for px, py in pts])
    elif hair_style == "Mohawk":
        pygame.draw.rect(surf, hair_color, (int(hx - 4 * scale), int(hy - hr - 11 * scale), int(8 * scale), int(14 * scale)), border_radius=3)
    elif hair_style == "Crew":
        pygame.draw.arc(surf, hair_color, (hx - hr, hy - hr - 2, hr * 2, hr * 1.4), 0, math.pi, max(3, int(6 * scale)))
    else:
        pygame.draw.line(surf, hair_color, (int(hx - facing * 8 * scale), int(hy - hr + 2)), (int(hx + facing * 8 * scale), int(hy - hr + 2)), max(3, int(5 * scale)))


def draw_side_character(surf, x, y, aim_angle, suit_color, accent_color, walk_phase=0.0, scale=1.0,
                        hit_flash=False, is_player=True, is_boss=False, on_ground=True,
                        weapon_key="rifle", recoil=0.0, muzzle_flash=False, swinging=False,
                        reload_ratio=0.0, expression="neutral", facing_override=None,
                        hair_style="Spiky", brow_style="Angry", tint_style="Default"):
    cx, cy = int(x), int(y)
    if facing_override in (-1, 1):
        facing = facing_override
    else:
        facing = -1 if math.cos(aim_angle) < 0 else 1

    tinted_suit = apply_tint(suit_color, tint_style) if is_player else suit_color
    base = WHITE if hit_flash else tinted_suit
    dark = WHITE if hit_flash else darken(tinted_suit, 0.45)
    skin = WHITE if hit_flash else (SKIN if is_player else SKIN_DARK)
    vest = WHITE if hit_flash else (VEST_OLIVE if is_player else darken(VEST_DARK, 0.85))
    helmet = WHITE if hit_flash else (HELMET_CAMO if is_player else darken(RED, 0.65))
    hair_col = WHITE if hit_flash else (YELLOW if is_player else BLACK)

    bob_y = int(abs(math.sin(walk_phase)) * -4.2 * scale) if (on_ground and not swinging) else 0
    cy += bob_y

    pygame.draw.rect(surf, base, (cx - facing * 13 * scale - 6 * scale, cy - 12 * scale, 12 * scale, 19 * scale), border_radius=4)

    stride = 11.5 * scale if swinging else (0 if not on_ground else math.sin(walk_phase) * 12.0 * scale)
    lift_l = max(0.0, -math.cos(walk_phase)) * 6.5 * scale if on_ground else 3.5 * scale
    lift_r = max(0.0, math.cos(walk_phase)) * 6.5 * scale if on_ground else 3.5 * scale
    pygame.draw.line(surf, dark, (cx - 2 * scale, cy + 5 * scale), (cx - stride, cy + 19 * scale - lift_l), max(3, int(7 * scale)))
    pygame.draw.line(surf, dark, (cx + 2 * scale, cy + 5 * scale), (cx + stride, cy + 19 * scale - lift_r), max(3, int(7 * scale)))
    arm_swing = math.cos(walk_phase) * 5.0 * scale if on_ground else 0.0
    pygame.draw.line(surf, skin, (cx - facing * 4 * scale, cy - 4 * scale), (cx + facing * (8 * scale + arm_swing), cy + 4 * scale), max(3, int(5 * scale)))

    pygame.draw.rect(surf, vest, (cx - 11 * scale, cy - 11 * scale, 22 * scale, 20 * scale), border_radius=5)

    hx, hy = cx + facing * 3.5 * scale, cy - 22 * scale
    hr = 12.2 * scale
    pygame.draw.circle(surf, skin, (int(hx), int(hy)), int(hr))
    pygame.draw.arc(surf, helmet, (hx - hr - 1, hy - hr - 2, hr * 2 + 2, hr * 1.65), 0, math.pi, max(4, int(7 * scale)))
    if is_player:
        draw_hair_style(surf, hx, hy, hr, facing, hair_style, hair_col, scale)

    eye_ox = facing * 4.5 * scale
    eye_oy = 0.0
    for side in (-3.2, 3.2):
        ex = hx + eye_ox + side * 0.55 * scale
        ey = hy + eye_oy
        pygame.draw.circle(surf, WHITE, (int(ex), int(ey)), max(2, int(3.4 * scale)))
        pygame.draw.circle(surf, BLACK, (int(ex + facing * 1.4 * scale), int(ey)), max(1, int(1.8 * scale)))

        brow_mode = "hurt" if expression == "hurt" else ("happy" if expression == "happy" else brow_style)
        if brow_mode == "Angry":
            pygame.draw.line(surf, BLACK, (ex - facing * 3.5 * scale, ey - 5.2 * scale), (ex + facing * 3.5 * scale, ey - 2.4 * scale), max(2, int(2.4 * scale)))
        elif brow_mode == "Raised":
            pygame.draw.line(surf, BLACK, (ex - 3.5 * scale, ey - 5.8 * scale), (ex + 3.5 * scale, ey - 5.8 * scale), max(2, int(2.2 * scale)))
        elif brow_mode == "hurt":
            pygame.draw.line(surf, RED, (ex - facing * 3.5 * scale, ey - 2.2 * scale), (ex + facing * 3.5 * scale, ey - 5.2 * scale), max(2, int(2.4 * scale)))
        elif brow_mode == "happy":
            pygame.draw.arc(surf, BLACK, (ex - 3 * scale, ey - 2.5 * scale, 6 * scale, 5 * scale), 0, math.pi, max(2, int(2 * scale)))
        else:
            pygame.draw.line(surf, BLACK, (ex - 3.2 * scale, ey - 4.2 * scale), (ex + 3.2 * scale, ey - 4.2 * scale), max(2, int(2 * scale)))

    mx = hx + eye_ox
    my = hy + 5.6 * scale
    if muzzle_flash:
        pygame.draw.circle(surf, BLACK, (int(mx), int(my)), max(3, int(4.4 * scale)))
        pygame.draw.circle(surf, ORANGE, (int(mx), int(my)), max(1, int(2.2 * scale)))
    elif expression == "happy":
        pygame.draw.arc(surf, BLACK, (mx - 4.5 * scale, my - 3 * scale, 9 * scale, 6.5 * scale), math.pi, math.tau, max(2, int(2 * scale)))
    elif expression == "hurt":
        pygame.draw.circle(surf, RED, (int(mx), int(my + 1 * scale)), max(2, int(3.0 * scale)))
    elif expression == "angry":
        pygame.draw.line(surf, BLACK, (mx - 4 * scale, my + 1 * scale), (mx + 4 * scale, my - 1 * scale), max(2, int(2.4 * scale)))
    elif expression == "focus":
        pygame.draw.circle(surf, BLACK, (int(mx), int(my + 1 * scale)), max(1, int(2.0 * scale)))
    else:
        pygame.draw.line(surf, BLACK, (mx - 3 * scale, my), (mx + 3 * scale, my), max(1, int(2 * scale)))

    if swinging:
        pygame.draw.line(surf, RED, (hx - 5 * scale, hy - 2 * scale), (hx + 6 * scale, hy - 2 * scale), 2)
    if is_boss:
        pygame.draw.polygon(surf, YELLOW, [(hx - 9 * scale, hy - 10 * scale), (hx - 13 * scale, hy - 22 * scale), (hx - 2 * scale, hy - 13 * scale)])
        pygame.draw.polygon(surf, YELLOW, [(hx + 9 * scale, hy - 10 * scale), (hx + 13 * scale, hy - 22 * scale), (hx + 2 * scale, hy - 13 * scale)])
    draw_weapon_shape(surf, cx + math.cos(aim_angle) * 14 * scale, cy - 2 * scale + math.sin(aim_angle) * 14 * scale,
                      aim_angle, weapon_key, scale * 0.95, recoil, muzzle_flash, reload_ratio=reload_ratio)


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
    def __init__(self, x, y, vx, vy, color, radius, life, drag=0.92, is_casing=False):
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.color, self.radius, self.life, self.max_life = color, radius, life, life
        self.drag, self.is_casing = drag, is_casing
        self.angle = random.uniform(0, 360)
        self.spin = random.uniform(-540, 540)

    def update(self, dt, walls=None, one_ways=None, wh=HEIGHT):
        self.life -= dt
        self.vy += GRAVITY * (0.55 if self.is_casing else 0.35) * dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.angle += self.spin * dt
        f = self.drag ** (dt * 60)
        self.vx *= f
        self.vy *= f
        if self.is_casing and walls is not None:
            gy = find_ground_y(self.x, self.y - 6, walls, one_ways or [], wh)
            if self.y >= gy:
                self.y = gy
                self.vy = -abs(self.vy) * 0.38
                self.vx *= 0.65

    def draw(self, surf, cx, cy, show_casing=True):
        if self.life <= 0:
            return
        sx, sy = int(self.x - cx), int(self.y - cy)
        if self.is_casing and show_casing:
            c_surf = pygame.Surface((8, 3), pygame.SRCALPHA)
            pygame.draw.rect(c_surf, YELLOW, (0, 0, 8, 3), border_radius=1)
            rot = pygame.transform.rotate(c_surf, self.angle)
            surf.blit(rot, rot.get_rect(center=(sx, sy)))
        elif not self.is_casing:
            r = max(1, int(self.radius * (self.life / self.max_life)))
            pygame.draw.circle(surf, self.color, (sx, sy), r)


class Projectile:
    def __init__(self, x, y, angle, speed, damage, radius, color, from_player):
        self.x, self.y = x, y
        self.prev_x, self.prev_y = x, y
        self.vx, self.vy = math.cos(angle) * speed, math.sin(angle) * speed
        self.damage, self.radius, self.color, self.from_player = damage, radius, color, from_player
        self.life = 1.8

    def update(self, dt):
        self.life -= dt
        self.prev_x, self.prev_y = self.x, self.y
        self.x += self.vx * dt
        self.y += self.vy * dt

    def draw(self, surf, glow, gcfg, cx, cy):
        sx, sy = self.x - cx, self.y - cy
        psx, psy = self.prev_x - cx, self.prev_y - cy
        r = self.radius
        if gcfg["tracers"]:
            pygame.draw.line(surf, self.color, (int(psx), int(psy)), (int(sx), int(sy)), max(4, r // 2))
        if gcfg["glow"]:
            glow.draw_glow(surf, sx, sy, self.color, r * 2.8, gcfg["glow_int"])
        pygame.draw.circle(surf, self.color, (int(sx), int(sy)), r)
        pygame.draw.circle(surf, WHITE, (int(sx), int(sy)), max(3, r // 2))
        pygame.draw.circle(surf, BLACK, (int(sx), int(sy)), r, 2)


ROLE_STYLE = {
    "gunner":     (ORANGE, "rifle",   65,  152, 11,  350, 1.80),
    "rusher":     (PINK,   "smg",     48,  212, 9,   420, 1.00),
    "sniper":     (PURPLE, "sniper",  75,  118, 26,  820, 2.25),
    "heavy":      (YELLOW, "shotgun", 105, 128, 14,  430, 1.55),
    "stalker":    (CYAN,   "plasma",  85,  235, 16,  520, 1.35),
    "juggernaut": (RED,    "railgun", 155, 112, 28,  720, 1.85),
}


class Enemy:
    def __init__(self, x, y, wave, stage_cfg, is_boss=False):
        self.x, self.y = x, y
        self.vx = self.vy = 0.0
        self.is_boss = is_boss
        if is_boss:
            self.role = f"Boss Lv.{stage_cfg['stage']}"
            self.radius = 24
            base_hp, base_spd, base_dmg, speed_bullet, cd = 380, 118, 18, 430, 1.30
            self.color = RED
            self.weapon = "railgun"
        else:
            role = random.choice(stage_cfg["enemy_roles"])
            self.role = role
            self.radius = 18 if role in ("heavy", "juggernaut") else 15
            col, wpn, base_hp, base_spd, base_dmg, speed_bullet, cd = ROLE_STYLE[role]
            self.color = col
            self.weapon = wpn

        self.on_ground = False
        hp_m = stage_cfg["hp_mult"]
        spd_m = stage_cfg["speed_mult"]
        dmg_m = stage_cfg["dmg_mult"]
        self.max_hp = (base_hp + wave * 12) * hp_m
        self.hp = self.max_hp
        self.speed = base_spd * spd_m
        self.damage = base_dmg * dmg_m
        self.bullet_speed = speed_bullet
        self.base_cd = cd
        self.walk_phase = random.uniform(0, math.tau)
        self.hit_timer = 0.0
        self.fire_cd = random.uniform(0.7, 1.5)
        self.jump_cd = random.uniform(0.5, 1.2)
        self.strafe_dir = random.choice([-1, 1])
        self.strafe_timer = random.uniform(1.0, 2.4)
        self.dir = -1
        self.web_slow_timer = 0.0

    def body_rect(self):
        scale = 1.38 if self.is_boss else (1.16 if self.role in ("heavy", "juggernaut") else 1.0)
        w = int(34 * scale)
        h = int(60 * scale)
        return pygame.Rect(int(self.x - w // 2), int(self.y - 34 * scale), w, h)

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

        if dist > 980:
            self.dir = self.strafe_dir
            tvx = self.dir * self.speed * 0.65 * slow_mult
        elif self.hp < self.max_hp * 0.25 and not self.is_boss and self.role not in ("rusher", "stalker"):
            self.dir = -1 if dx >= 0 else 1
            tvx = self.dir * self.speed * 1.15 * slow_mult
        elif los and dist < 760:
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
        if self.fire_cd <= 0 and los and dist < 960:
            rate_pen = 1.6 if self.web_slow_timer > 0 else 1.0
            self.fire_cd = self.base_cd * rate_pen
            if self.is_boss:
                for sp in (-0.24, -0.12, 0.0, 0.12, 0.24):
                    projectiles.append(Projectile(self.x, self.y, angle + sp, self.bullet_speed, self.damage, 12, RED, False))
            elif self.role == "heavy":
                for sp in (-0.18, -0.08, 0.0, 0.08, 0.18):
                    projectiles.append(Projectile(self.x, self.y, angle + sp, self.bullet_speed, self.damage * 0.55, 11, YELLOW, False))
            else:
                spread = 0.0 if self.role == "sniper" else 0.08
                projectiles.append(Projectile(self.x, self.y, angle + random.uniform(-spread, spread), self.bullet_speed, self.damage, 11, self.color, False))

    def draw(self, surf, glow, gcfg, walls, one_ways, wh, cx, cy):
        if gcfg["shadows"]:
            gy = find_ground_y(self.x, self.y, walls, one_ways, wh)
            draw_ground_shadow(surf, self.x, self.y, gy, self.radius, cx, cy, gcfg["shadow_alpha"])
        sx, sy = self.x - cx, self.y - cy
        scale = 1.38 if self.is_boss else (1.16 if self.role in ("heavy", "juggernaut") else 1.0)
        facing = 1 if self.vx > 10 else (-1 if self.vx < -10 else self.dir)
        angle = 0 if facing > 0 else math.pi
        expr = "hurt" if self.hit_timer > 0 else ("angry" if (self.is_boss or self.fire_cd < 0.35) else "neutral")
        draw_side_character(surf, sx, sy, angle, self.color, YELLOW, self.walk_phase, scale, self.hit_timer > 0,
                            False, self.is_boss, self.on_ground, self.weapon, expression=expr, facing_override=facing)
        if self.web_slow_timer > 0:
            pygame.draw.circle(surf, WEB_WHITE, (int(sx), int(sy)), int(22 * scale), 2)
        bw = int(52 * scale)
        bx, by = int(sx - bw // 2), int(sy - 48 * scale)
        pygame.draw.rect(surf, BLACK, (bx - 1, by - 1, bw + 2, 7))
        pygame.draw.rect(surf, RED, (bx, by, int(bw * max(0.0, self.hp / self.max_hp)), 5))


class Player:
    def __init__(self, cfg, custom=None):
        self.cfg = cfg
        self.custom = custom or {"hair_style": "Spiky", "brow_style": "Angry", "tint_style": "Default"}
        self.x, self.y = 180.0, 260.0
        self.vx = self.vy = 0.0
        self.radius = 16
        self.on_ground = False
        self.jumps_left = 2
        self.max_hp, self.hp = cfg["max_hp"], cfg["max_hp"]
        self.weapon = cfg["default_weapon"]
        self.ammo = {k: v["mag_size"] for k, v in WEAPONS.items()}
        self.reloading = False
        self.reload_timer = self.reload_duration = self.fire_cd = 0.0
        self.walk_phase = self.hit_timer = self.happy_timer = self.aim_angle = self.muzzle_flash = self.recoil = 0.0
        self.facing = 1

        self.kills_in_run = 0
        self.skills_ready = {"overdrive": False, "heal": False, "strike": False}
        self.overdrive_timer = 0.0
        self.heal_buff_timer = 0.0
        self.invuln_timer = 0.0

        self.web_active = False
        self.web_anchor = (0.0, 0.0)
        self.web_length = 0.0
        self.web_timer = 0.0
        self.web_cooldown = 0.0
        self.web_max_cooldown = 3.0

    def body_rect(self):
        return pygame.Rect(int(self.x - 20), int(self.y - 36), 40, 62)

    def add_kill(self, floating_texts, sfx):
        self.kills_in_run += 1
        self.happy_timer = 1.4
        if self.kills_in_run >= 3 and not self.skills_ready["overdrive"] and self.overdrive_timer <= 0:
            self.skills_ready["overdrive"] = True
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 45, "Z READY", YELLOW))
        if self.kills_in_run >= 4 and not self.skills_ready["heal"] and self.heal_buff_timer <= 0:
            self.skills_ready["heal"] = True
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 45, "X READY", GREEN))
        if self.kills_in_run >= 5 and not self.skills_ready["strike"]:
            self.skills_ready["strike"] = True
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 45, "C READY", ORANGE))

    def use_skill_overdrive(self, floating_texts, sfx):
        if self.skills_ready["overdrive"]:
            self.skills_ready["overdrive"] = False
            self.overdrive_timer = 60.0
            self.ammo[self.weapon] = WEAPONS[self.weapon]["mag_size"]
            self.reloading = False
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 40, "OVERDRIVE", YELLOW))

    def use_skill_heal(self, floating_texts, sfx):
        if self.skills_ready["heal"]:
            self.skills_ready["heal"] = False
            self.hp = min(self.max_hp, self.hp + 70)
            self.heal_buff_timer = 60.0
            self.invuln_timer = 4.0
            sfx.play("skill")
            floating_texts.append(FloatingText(self.x, self.y - 40, "+70 HP", GREEN))

    def use_skill_strike(self, enemies, crates, barrels, particles, floating_texts, shake, sfx, strike_zones, gcfg):
        if self.skills_ready["strike"]:
            self.skills_ready["strike"] = False
            self.kills_in_run = 0
            strike_zones.append(StrikeZone(self.x, self.y, duration=60.0))
            floating_texts.append(FloatingText(self.x, self.y - 45, "STRIKE", ORANGE))
            trigger_explosion(self.x, self.y, 380, 190, enemies, crates, barrels, particles, floating_texts, shake, sfx, self, ignore_player=True, gcfg=gcfg)

    def try_web_swing(self, world_mouse, walls, one_ways, enemies, particles, floating_texts, sfx, gcfg):
        if self.web_cooldown > 0:
            return
        for e in enemies:
            if math.hypot(e.x - world_mouse[0], e.y - world_mouse[1]) <= 95:
                e.web_slow_timer = 3.0
                e.hit_timer = 0.15

        anchor, hit_wall = find_anchor_point(self.x, self.y, world_mouse[0], world_mouse[1], walls, one_ways, max_dist=560)
        self.web_anchor = anchor
        dist = max(90.0, math.hypot(anchor[0] - self.x, anchor[1] - self.y))
        self.web_length = min(dist * 0.85, 380.0)
        self.web_active = True
        self.web_timer = 1.15 if hit_wall else 0.35
        self.web_cooldown = self.web_max_cooldown
        self.jumps_left = 2

        ang = math.atan2(anchor[1] - self.y, anchor[0] - self.x)
        zip_speed = 540 if hit_wall else 460
        self.vx = self.vx * 0.35 + math.cos(ang) * zip_speed
        self.vy = self.vy * 0.35 + math.sin(ang) * zip_speed - 110
        sfx.play("web")
        count = max(2, int(12 * gcfg["particles"]))
        for _ in range(count):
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

    def switch_weapon(self, step, allowed_weapons=None):
        pool = allowed_weapons if allowed_weapons else WEAPON_ORDER
        cur = self.weapon if self.weapon in pool else pool[0]
        self.set_weapon(pool[(pool.index(cur) + step) % len(pool)])

    def start_reload(self, sfx=None):
        mag = WEAPONS[self.weapon]["mag_size"]
        if not self.reloading and self.ammo[self.weapon] < mag:
            self.reloading = True
            self.reload_duration = WEAPONS[self.weapon]["reload_time"]
            self.reload_timer = self.reload_duration
            if sfx:
                sfx.play("reload_start")

    def try_jump(self, particles=None, gcfg=None):
        if self.web_active:
            self.release_web(jump_boost=True)
            return
        if self.jumps_left > 0:
            self.vy = JUMP_VELOCITY if self.jumps_left == 2 else JUMP_VELOCITY * 0.9
            self.on_ground = False
            self.jumps_left -= 1
            if particles is not None:
                mult = gcfg["particles"] if gcfg else 1.0
                for _ in range(max(1, int(7 * mult))):
                    particles.append(Particle(self.x, self.y + self.radius, random.uniform(-90, 90), random.uniform(-40, 20), WHITE, 4, 0.25))

    def fire(self, projectiles, particles, shake, sfx, gcfg):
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
        self.muzzle_flash = 0.14
        self.recoil = min(1.0, self.recoil + 0.65)
        sfx.play("heavy" if self.weapon in ("shotgun", "sniper", "railgun") else "shot")
        mx = self.x + math.cos(self.aim_angle) * 24
        my = self.y - 2 + math.sin(self.aim_angle) * 24
        eject_ang = self.aim_angle + math.pi * 0.55
        if gcfg["particles"] >= 0.4:
            particles.append(Particle(mx, my, math.cos(eject_ang) * 120, math.sin(eject_ang) * 120 - 80, YELLOW, 3, 0.9, drag=0.96, is_casing=True))
        for _ in range(w["pellets"]):
            ang = self.aim_angle + random.uniform(-w["spread"], w["spread"])
            projectiles.append(Projectile(self.x + math.cos(ang) * 32, self.y - 2 + math.sin(ang) * 32, ang, w["speed"], dmg, w["radius"], w["color"], True))
        shake.add(w["shake"] * 0.03)
        if self.ammo[self.weapon] <= 0:
            self.start_reload(sfx)

    def update(self, dt, move_dir, drop_through, aim_target, firing, walls, one_ways, extra_rects, projectiles, particles, shake, ww, wh, sfx, gcfg, aim_angle_override=None):
        self.fire_cd = max(0.0, self.fire_cd - dt)
        self.hit_timer = max(0.0, self.hit_timer - dt)
        self.happy_timer = max(0.0, self.happy_timer - dt)
        self.muzzle_flash = max(0.0, self.muzzle_flash - dt)
        self.recoil = max(0.0, self.recoil - dt * 4.5)
        self.overdrive_timer = max(0.0, self.overdrive_timer - dt)
        self.heal_buff_timer = max(0.0, self.heal_buff_timer - dt)
        self.invuln_timer = max(0.0, self.invuln_timer - dt)
        self.web_cooldown = max(0.0, self.web_cooldown - dt)

        if self.reloading:
            self.reload_timer -= dt
            if self.reload_timer <= 0:
                self.ammo[self.weapon] = WEAPONS[self.weapon]["mag_size"]
                self.reloading = False
                self.reload_timer = 0.0
                sfx.play("reload_done")

        spd = self.cfg["speed"] * (1.35 if self.overdrive_timer > 0 else 1.0)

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

        was_on_ground = self.on_ground
        prev_vy = self.vy
        self.x, self.y, self.vx, self.vy, self.on_ground = move_body_side_scroller(
            self.x, self.y, self.vx, self.vy, self.radius, dt, walls, one_ways, drop_through, ww, wh, extra_rects
        )
        if self.on_ground:
            self.jumps_left = 2
            if not was_on_ground and prev_vy > 360:
                for _ in range(max(1, int(6 * gcfg["particles"]))):
                    particles.append(Particle(self.x, self.y + self.radius, random.uniform(-110, 110), random.uniform(-50, 0), WHITE, 4, 0.25))
            if self.web_active and self.web_timer < 0.85:
                self.web_active = False
        if abs(self.vx) > 20 and self.on_ground:
            self.walk_phase += dt * 13

        if move_dir != 0:
            self.facing = 1 if move_dir > 0 else -1
        elif abs(self.vx) > 28:
            self.facing = 1 if self.vx > 0 else -1

        if aim_angle_override is not None:
            self.aim_angle = aim_angle_override
        elif aim_target is not None:
            self.aim_angle = math.atan2(aim_target[1] - self.y, aim_target[0] - self.x)
        elif move_dir != 0:
            self.aim_angle = 0.0 if move_dir > 0 else math.pi

        if firing:
            self.fire(projectiles, particles, shake, sfx, gcfg)

    def take_damage(self, amt):
        if self.invuln_timer > 0:
            return
        self.hit_timer = 0.35
        if self.heal_buff_timer > 0:
            amt *= 0.65
        self.hp = max(0, self.hp - amt)

    def draw(self, surf, glow, gcfg, font, walls, one_ways, wh, cx, cy, show_aim_line=False):
        if gcfg["shadows"]:
            gy = find_ground_y(self.x, self.y, walls, one_ways, wh)
            draw_ground_shadow(surf, self.x, self.y, gy, self.radius, cx, cy, gcfg["shadow_alpha"])
        sx, sy = self.x - cx, self.y - cy
        if show_aim_line:
            ex = sx + math.cos(self.aim_angle) * 185
            ey = sy + math.sin(self.aim_angle) * 185
            pygame.draw.line(surf, WEAPONS[self.weapon]["color"], (int(sx), int(sy)), (int(ex), int(ey)), 2)
        if self.web_active:
            ax, ay = self.web_anchor[0] - cx, self.web_anchor[1] - cy
            pygame.draw.line(surf, WEB_SHADOW, (int(sx), int(sy - 4)), (int(ax), int(ay)), 5)
            pygame.draw.line(surf, WEB_WHITE, (int(sx), int(sy - 4)), (int(ax), int(ay)), 2)
            pygame.draw.circle(surf, WEB_WHITE, (int(ax), int(ay)), 5)

        aura_color = RED if self.web_active else (YELLOW if self.overdrive_timer > 0 else self.cfg["color"])
        if gcfg["glow"]:
            glow.draw_glow(surf, sx, sy, aura_color, 36, gcfg["glow_int"])
        if self.invuln_timer > 0 or self.heal_buff_timer > 0:
            pygame.draw.circle(surf, GREEN, (int(sx), int(sy)), 32, 3)

        reload_ratio = max(0.0, min(1.0, 1.0 - (self.reload_timer / self.reload_duration))) if (self.reloading and self.reload_duration > 0) else 0.0
        if self.hit_timer > 0 or self.hp < self.max_hp * 0.30:
            expr = "hurt"
        elif self.happy_timer > 0:
            expr = "happy"
        elif self.reloading:
            expr = "focus"
        elif self.overdrive_timer > 0 or self.muzzle_flash > 0:
            expr = "angry"
        else:
            expr = "neutral"

        draw_side_character(
            surf, sx, sy, self.aim_angle, RED if self.web_active else self.cfg["color"], WHITE,
            self.walk_phase, 1.08, self.hit_timer > 0, True, False, self.on_ground,
            self.weapon, self.recoil, self.muzzle_flash > 0, swinging=self.web_active,
            reload_ratio=reload_ratio, expression=expr, facing_override=self.facing,
            hair_style=self.custom["hair_style"], brow_style=self.custom["brow_style"], tint_style=self.custom["tint_style"],
        )

        if self.reloading and self.reload_duration > 0:
            bw, bh = 70, 8
            bx, by = int(sx - bw // 2), int(sy - 58)
            pygame.draw.rect(surf, BLACK, (bx - 1, by - 1, bw + 2, bh + 2), border_radius=3)
            pygame.draw.rect(surf, YELLOW, (bx, by, int(bw * reload_ratio), bh), border_radius=3)


def draw_map(surf, map_cfg, gcfg, walls, one_ways, props, cx, cy):
    surf.fill(map_cfg["bg_color"])
    step = TILE_SIZE * gcfg["grid_step"]
    for x in range(int(cx // step) * step, int(cx + WIDTH) + step, step):
        pygame.draw.line(surf, map_cfg["grid_color"], (x - cx, 0), (x - cx, HEIGHT), 1)
    for y in range(int(cy // step) * step, int(cy + HEIGHT) + step, step):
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
    mw, mh = 220, 112
    mx0, my0 = WIDTH - mw - 18, 16
    pygame.draw.rect(surf, (12, 16, 24), (mx0, my0, mw, mh), border_radius=8)
    pygame.draw.rect(surf, (90, 110, 140), (mx0, my0, mw, mh), 2, border_radius=8)
    sx, sy = mw / ww, mh / wh
    for w in walls[::3]:
        pygame.draw.rect(surf, (80, 90, 110), (mx0 + w.x * sx, my0 + w.y * sy, max(2, w.width * sx), max(2, w.height * sy)))
    pygame.draw.rect(surf, WHITE, (mx0 + cx * sx, my0 + cy * sy, WIDTH * sx, HEIGHT * sy), 1)
    for e in enemies:
        pygame.draw.circle(surf, YELLOW if e.is_boss else RED, (int(mx0 + e.x * sx), int(my0 + e.y * sy)), 4 if e.is_boss else 2)
    pygame.draw.circle(surf, CYAN, (int(mx0 + player.x * sx), int(my0 + player.y * sy)), 4)


def draw_bottom_hud(surf, font, player, strike_zones):
    bar_y = HEIGHT - 54
    bar_h = 46

    hp_box = pygame.Rect(WIDTH // 2 - 335, bar_y, 235, bar_h)
    pygame.draw.rect(surf, (18, 22, 30), hp_box, border_radius=8)
    pygame.draw.rect(surf, RED, hp_box, 2, border_radius=8)
    hearts_total = 5
    ratio = max(0.0, min(1.0, player.hp / max(1.0, player.max_hp)))
    filled_hearts = int(round(ratio * hearts_total))
    for i in range(hearts_total):
        hx = hp_box.x + 28 + i * 44
        hy = hp_box.centery
        draw_heart(surf, hx, hy, 26, RED if i < filled_hearts else (55, 62, 75))

    w_cfg = WEAPONS[player.weapon]
    ammo_box = pygame.Rect(WIDTH // 2 - 92, bar_y, 184, bar_h)
    pygame.draw.rect(surf, (18, 22, 30), ammo_box, border_radius=8)
    pygame.draw.rect(surf, YELLOW if player.reloading else w_cfg["color"], ammo_box, 2, border_radius=8)
    if player.reloading:
        ammo_txt = f"{max(0.0, player.reload_timer):.1f}s"
        col = YELLOW
    else:
        ammo_txt = f"{player.ammo[player.weapon]}/{w_cfg['mag_size']}"
        col = WHITE
    lbl = font.render(ammo_txt, True, col)
    surf.blit(lbl, lbl.get_rect(center=ammo_box.center))

    sk_box = pygame.Rect(WIDTH // 2 + 100, bar_y, 235, bar_h)
    pygame.draw.rect(surf, (18, 22, 30), sk_box, border_radius=8)
    pygame.draw.rect(surf, ORANGE, sk_box, 2, border_radius=8)
    rem_c = int(strike_zones[0].timer) if strike_zones else 0
    items = [
        ("overdrive", YELLOW, int(player.overdrive_timer) if player.overdrive_timer > 0 else (1 if player.skills_ready["overdrive"] else 0)),
        ("heal",      GREEN,  int(player.heal_buff_timer) if player.heal_buff_timer > 0 else (1 if player.skills_ready["heal"] else 0)),
        ("strike",    ORANGE, rem_c if rem_c > 0 else (1 if player.skills_ready["strike"] else 0)),
    ]
    for i, (icon_kind, col, val) in enumerate(items):
        ix = sk_box.x + 12 + i * 74
        ir = pygame.Rect(ix, sk_box.y + 6, 62, sk_box.height - 12)
        pygame.draw.rect(surf, darken(col, 0.35) if val > 0 else (34, 40, 52), ir, border_radius=6)
        pygame.draw.rect(surf, col if val > 0 else GRAY, ir, 2, border_radius=6)
        if val > 1:
            draw_skill_icon(surf, icon_kind, ir.left + 15, ir.centery, WHITE, 14)
            t_surf = font.render(f"{val}s", True, WHITE)
            surf.blit(t_surf, t_surf.get_rect(midleft=(ir.left + 26, ir.centery)))
        elif val == 1:
            draw_skill_icon(surf, icon_kind, ir.left + 18, ir.centery, WHITE, 16)
            t_surf = font.render("!", True, WHITE)
            surf.blit(t_surf, t_surf.get_rect(midleft=(ir.left + 32, ir.centery)))
        else:
            draw_skill_icon(surf, icon_kind, ir.centerx, ir.centery, GRAY, 18)


def spawn_wave(wave, ww, wh, stage_cfg):
    count = stage_cfg["enemy_count"] + (wave - 1) * 2
    return [
        Enemy(
            random.uniform(ww * 0.30, ww - 160),
            random.uniform(120, wh - 200),
            wave,
            stage_cfg,
            is_boss=(wave % WAVES_PER_STAGE == 0 and i == 0),
        )
        for i in range(min(16, count))
    ]


def trigger_explosion(x, y, radius, damage, enemies, crates, barrels, particles, floating_texts, shake, sfx, player, ignore_player=False, gcfg=None):
    shake.add(0.45)
    sfx.play("explosion")
    mult = gcfg["particles"] if gcfg else 1.0
    for _ in range(max(4, int(36 * mult))):
        ang = random.uniform(0, math.tau)
        spd = random.uniform(90, 520)
        particles.append(Particle(x, y, math.cos(ang) * spd, math.sin(ang) * spd, random.choice([ORANGE, RED, YELLOW]), 7, 0.55))
    for e in enemies:
        d = math.hypot(e.x - x, e.y - y)
        if d <= radius:
            dmg = damage * max(0.25, 1.0 - d / radius)
            e.hp -= dmg
            e.hit_timer = 0.2
            floating_texts.append(FloatingText(e.x, e.y - 28, f"-{int(dmg)}", ORANGE))
    for c in crates:
        if math.hypot(c.rect.centerx - x, c.rect.centery - y) <= radius:
            c.take_damage(damage)
    for b in barrels:
        if not b.exploded and math.hypot(b.rect.centerx - x, b.rect.centery - y) <= radius * 0.7:
            b.exploded = True
    if not ignore_player and math.hypot(player.x - x, player.y - y) <= radius * 0.65:
        player.take_damage(damage * 0.35)


def build_touch_buttons():
    return [
        TouchButton("jump_move", (112, HEIGHT - 332, 104, 72),  "▲ JUMP", GREEN, hold=False),
        TouchButton("left",      (28,  HEIGHT - 238, 102, 92),  "◀",      CYAN,  hold=True),
        TouchButton("right",     (198, HEIGHT - 238, 102, 92),  "▶",      CYAN,  hold=True),
        TouchButton("down",      (112, HEIGHT - 124, 104, 64),  "▼",      WHITE, hold=True),

        TouchButton("jump",   (WIDTH - 405, HEIGHT - 220, 112, 82),  "JUMP",   GREEN,     hold=False),
        TouchButton("web",    (WIDTH - 405, HEIGHT - 118, 112, 72),  "WEB",    WEB_WHITE, hold=False),
        TouchButton("reload", (WIDTH - 405, HEIGHT - 322, 112, 64),  "RELOAD", YELLOW,    hold=False),
        TouchButton("weapon", (WIDTH - 255, HEIGHT - 345, 122, 62),  "WPN",    PURPLE,    hold=False),

        TouchButton("skill_z",  (WIDTH - 595, 18, 96, 52), "", YELLOW, hold=False, icon="overdrive"),
        TouchButton("skill_x",  (WIDTH - 485, 18, 96, 52), "", GREEN,  hold=False, icon="heal"),
        TouchButton("skill_c",  (WIDTH - 375, 18, 96, 52), "", ORANGE, hold=False, icon="strike"),
        TouchButton("settings", (24,  18, 98, 50), "SET", CYAN,  hold=False),
        TouchButton("pause",    (136, 18, 84, 50), "II",  WHITE, hold=False),
    ]


def apply_touch_layout(touch_buttons, aim_joystick, scale, layout_name):
    if layout_name == "Wide":
        offsets = {
            "left": (-10, 10), "right": (18, 10), "jump_move": (4, -14), "down": (4, 12),
            "jump": (-32, 0), "web": (-32, 0), "reload": (-32, 0), "weapon": (-24, 0),
            "skill_z": (0, 0), "skill_x": (0, 0), "skill_c": (0, 0), "settings": (-14, 0), "pause": (-14, 0),
        }
        joy_offset = (14, 10)
    elif layout_name == "Compact":
        offsets = {
            "left": (12, -10), "right": (-12, -10), "jump_move": (0, 8), "down": (0, -12),
            "jump": (22, -8), "web": (22, -10), "reload": (22, 8), "weapon": (16, 10),
            "skill_z": (0, 0), "skill_x": (0, 0), "skill_c": (0, 0), "settings": (0, 0), "pause": (0, 0),
        }
        joy_offset = (-14, -10)
    elif layout_name == "Split":
        offsets = {
            "left": (0, -24), "right": (0, -24), "jump_move": (0, -28), "down": (0, 8),
            "jump": (0, -34), "web": (0, -12), "reload": (0, 8), "weapon": (0, 12),
            "skill_z": (0, 0), "skill_x": (0, 0), "skill_c": (0, 0), "settings": (0, 0), "pause": (0, 0),
        }
        joy_offset = (0, -24)
    else:
        offsets = {}
        joy_offset = (0, 0)

    for b in touch_buttons:
        b.apply_transform(scale=scale, offset=offsets.get(b.action, (0, 0)))
    aim_joystick.apply_transform(scale=scale, offset=joy_offset)


def main():
    pygame.init()
    screen, disp_w, disp_h = get_display_surface()
    pygame.display.set_caption("Side-Scroller Arena Shooter")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 16, bold=True)
    hud_font = pygame.font.SysFont("arial", 20, bold=True)
    big_font = pygame.font.SysFont("arial", 46, bold=True)

    def compute_viewport(dw, dh):
        scale = min(dw / WIDTH, dh / HEIGHT)
        rw, rh = int(WIDTH * scale), int(HEIGHT * scale)
        ox = (dw - rw) // 2
        oy = (dh - rh) // 2
        return scale, rw, rh, ox, oy

    vp_scale, vp_w, vp_h, vp_ox, vp_oy = compute_viewport(disp_w, disp_h)

    def screen_to_game_pos(sx, sy):
        gx = int((sx - vp_ox) / max(0.0001, vp_scale))
        gy = int((sy - vp_oy) / max(0.0001, vp_scale))
        return max(0, min(WIDTH - 1, gx)), max(0, min(HEIGHT - 1, gy))

    def finger_to_game_pos(fx, fy):
        return screen_to_game_pos(fx * disp_w, fy * disp_h)

    glow, shake, sfx = GlowCache(), CameraShake(), SoundBank()
    touch_buttons = build_touch_buttons()
    aim_joystick = VirtualJoystick((WIDTH - 145, HEIGHT - 165), radius=70, knob_radius=28, color=ORANGE)
    show_touch_controls = True

    progress = load_progress()
    apply_touch_layout(touch_buttons, aim_joystick, progress["btn_scale"], progress["btn_layout"])

    selected_char = progress["selected_char"]
    selected_map = f"stage_{progress['unlocked_stage']}"
    status_msg = ""
    status_timer = 0.0

    state = "select_char"
    prev_state = "select_char"
    map_scroll = 0
    stage_index = 0
    stage_timer = 0.0
    last_reward = 0
    next_map_key = selected_map
    ww, wh, walls, one_ways, crates, barrels, props = parse_map(MAPS[selected_map])
    camera = Camera(ww, wh)
    player = None
    enemies, projectiles, particles, pickups, floating_texts, strike_zones = [], [], [], [], [], []
    crate_respawn_timers = []
    wave = score = 0
    mouse_held = False
    last_aim_world = None

    def set_status(msg):
        nonlocal status_msg, status_timer
        status_msg = msg
        status_timer = 2.2

    def open_settings():
        nonlocal prev_state, state
        if state != "settings":
            prev_state = state
            state = "settings"

    def load_stage(map_key):
        nonlocal selected_map, ww, wh, walls, one_ways, crates, barrels, props, camera
        selected_map = map_key
        ww, wh, walls, one_ways, crates, barrels, props = parse_map(MAPS[selected_map])
        camera = Camera(ww, wh)
        if player:
            place_player_on_spawn_crate(player, walls, one_ways, crates, wh)
            player.web_active = False
            allowed = MAPS[selected_map]["weapons"]
            if player.weapon not in allowed:
                player.set_weapon(allowed[-1])
        crate_respawn_timers.clear()
        projectiles.clear()
        pickups.clear()
        floating_texts.clear()
        strike_zones.clear()

    def start_game():
        nonlocal player, enemies, wave, score, stage_index, stage_timer, state
        stage_index = MAP_ORDER.index(selected_map)
        stage_timer = 0.0
        custom = {
            "hair_style": progress["hair_style"],
            "brow_style": progress["brow_style"],
            "tint_style": progress["tint_style"],
        }
        player = Player(CHARACTERS[selected_char], custom=custom)
        wave, score = 1, 0
        particles.clear()
        load_stage(selected_map)
        enemies = spawn_wave(wave, ww, wh, MAPS[selected_map])
        state = "playing"

    def handle_settings_click(pos):
        nonlocal state
        for i, fps_val in enumerate(FPS_OPTIONS):
            r = pygame.Rect(195 + i * 180, 190, 160, 50)
            if r.collidepoint(pos):
                progress["fps"] = fps_val
                save_progress(progress)
                return
        for i, g_name in enumerate(GRAPHICS_MODES):
            r = pygame.Rect(195 + i * 180, 305, 160, 50)
            if r.collidepoint(pos):
                progress["graphics"] = g_name
                save_progress(progress)
                return
        for i, b_scale in enumerate(BUTTON_SCALES):
            r = pygame.Rect(195 + i * 150, 420, 134, 50)
            if r.collidepoint(pos):
                progress["btn_scale"] = b_scale
                apply_touch_layout(touch_buttons, aim_joystick, progress["btn_scale"], progress["btn_layout"])
                save_progress(progress)
                return
        for i, l_name in enumerate(BUTTON_LAYOUTS):
            r = pygame.Rect(195 + i * 225, 535, 200, 50)
            if r.collidepoint(pos):
                progress["btn_layout"] = l_name
                apply_touch_layout(touch_buttons, aim_joystick, progress["btn_scale"], progress["btn_layout"])
                save_progress(progress)
                return
        back_r = pygame.Rect(WIDTH // 2 - 150, 640, 300, 64)
        if back_r.collidepoint(pos):
            state = prev_state

    def trigger_touch_press(action, finger_id, pos):
        nonlocal state, selected_char, selected_map, map_scroll
        if state == "settings":
            handle_settings_click(pos)
            return

        if state == "select_char":
            if pygame.Rect(WIDTH - 210, 28, 175, 56).collidepoint(pos):
                open_settings()
                return
            for i, k in enumerate(["1", "2", "3", "4", "5"]):
                rx, ry = 180 + i * 230, 265
                cfg = CHARACTERS[k]
                owned = k in progress["owned_chars"]
                if pygame.Rect(rx - 85, ry - 95, 170, 190).collidepoint(pos):
                    if owned:
                        selected_char = k
                        progress["selected_char"] = k
                        save_progress(progress)
                    else:
                        if progress["coins"] >= cfg["cost"]:
                            progress["coins"] -= cfg["cost"]
                            progress["owned_chars"].append(k)
                            selected_char = k
                            progress["selected_char"] = k
                            save_progress(progress)
                            sfx.play("pickup")
                        else:
                            set_status(f"Need {cfg['cost'] - progress['coins']}")
                    return

            for i, h_name in enumerate(HAIR_STYLES):
                if pygame.Rect(180 + i * 240, 425, 200, 44).collidepoint(pos):
                    progress["hair_style"] = h_name
                    save_progress(progress)
                    return
            for i, b_name in enumerate(BROW_STYLES):
                if pygame.Rect(180 + i * 240, 488, 200, 44).collidepoint(pos):
                    progress["brow_style"] = b_name
                    save_progress(progress)
                    return
            for i, t_name in enumerate(TINT_STYLES):
                if pygame.Rect(180 + i * 240, 551, 200, 44).collidepoint(pos):
                    progress["tint_style"] = t_name
                    save_progress(progress)
                    return

            if pygame.Rect(WIDTH // 2 - 170, 635, 340, 68).collidepoint(pos):
                state = "select_map"
            return

        if state == "select_map":
            if pygame.Rect(WIDTH - 210, 28, 175, 56).collidepoint(pos):
                open_settings()
                return
            if pygame.Rect(WIDTH // 2 - 300, 175, 130, 50).collidepoint(pos):
                map_scroll = max(0, map_scroll - 5)
                return
            if pygame.Rect(WIDTH // 2 + 170, 175, 130, 50).collidepoint(pos):
                map_scroll = min(5, map_scroll + 5)
                return
            for i in range(5):
                idx = map_scroll + i
                if idx < len(MAP_ORDER):
                    mk = MAP_ORDER[idx]
                    stage_num = idx + 1
                    unlocked = stage_num <= progress["unlocked_stage"]
                    y = 260 + i * 68
                    if pygame.Rect(WIDTH // 2 - 420, y - 26, 840, 56).collidepoint(pos):
                        if unlocked:
                            selected_map = mk
                        else:
                            set_status(f"LOCKED {stage_num - 1}")
            if pygame.Rect(WIDTH // 2 - 170, 635, 340, 66).collidepoint(pos):
                start_game()
            return

        if state == "gameover":
            if pygame.Rect(WIDTH // 2 - 170, HEIGHT // 2 + 75, 340, 72).collidepoint(pos):
                start_game()
            return

        if state == "paused":
            if pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 + 25, 155, 66).collidepoint(pos):
                state = "playing"
            if pygame.Rect(WIDTH // 2 - 78, HEIGHT // 2 + 25, 156, 66).collidepoint(pos):
                open_settings()
            if pygame.Rect(WIDTH // 2 + 96, HEIGHT // 2 + 25, 155, 66).collidepoint(pos):
                start_game()
            return

        gcfg = GRAPHICS_CFG[progress["graphics"]]
        if action in ("jump", "jump_move") and player:
            player.try_jump(particles, gcfg)
        elif action == "web" and player:
            aim_w = (player.x + math.cos(player.aim_angle) * 280, player.y + math.sin(player.aim_angle) * 280)
            player.try_web_swing(aim_w, walls, one_ways, enemies, particles, floating_texts, sfx, gcfg)
        elif action == "weapon" and player:
            player.switch_weapon(1, MAPS[selected_map]["weapons"])
        elif action == "reload" and player:
            player.start_reload(sfx)
        elif action == "skill_z" and player:
            player.use_skill_overdrive(floating_texts, sfx)
        elif action == "skill_x" and player:
            player.use_skill_heal(floating_texts, sfx)
        elif action == "skill_c" and player:
            player.use_skill_strike(enemies, crates, barrels, particles, floating_texts, shake, sfx, strike_zones, gcfg)
        elif action == "settings":
            open_settings()
        elif action == "pause":
            state = "paused" if state == "playing" else "playing"

    def handle_pointer_down(finger_id, pos):
        nonlocal mouse_held, last_aim_world
        is_touch = finger_id != "mouse"
        gcfg = GRAPHICS_CFG[progress["graphics"]]
        if state == "playing" and show_touch_controls:
            if aim_joystick.press(finger_id, pos):
                if player:
                    player.aim_angle = aim_joystick.angle
                    last_aim_world = (player.x + math.cos(player.aim_angle) * 280, player.y + math.sin(player.aim_angle) * 280)
                    if aim_joystick.wants_fire:
                        player.fire(projectiles, particles, shake, sfx, gcfg)
                return

            hit_btn = False
            for btn in touch_buttons:
                if btn.rect.collidepoint(pos):
                    btn.active_fingers.add(finger_id)
                    trigger_touch_press(btn.action, finger_id, pos)
                    hit_btn = True
            if not hit_btn and player and not is_touch and not touch_active:
                last_aim_world = (pos[0] + camera.x, pos[1] + camera.y)
                player.aim_angle = math.atan2(last_aim_world[1] - player.y, last_aim_world[0] - player.x)
                mouse_held = True
                player.fire(projectiles, particles, shake, sfx, gcfg)
        else:
            trigger_touch_press(None, finger_id, pos)
            if state == "playing" and player and not is_touch and not touch_active:
                mouse_held = True
                player.fire(projectiles, particles, shake, sfx, gcfg)

    def handle_pointer_move(finger_id, pos):
        nonlocal last_aim_world
        is_touch = finger_id != "mouse"
        if state == "playing" and show_touch_controls:
            if aim_joystick.move(finger_id, pos):
                if player:
                    player.aim_angle = aim_joystick.angle
                    last_aim_world = (player.x + math.cos(player.aim_angle) * 280, player.y + math.sin(player.aim_angle) * 280)
                return

            for btn in touch_buttons:
                if btn.hold:
                    if btn.rect.collidepoint(pos):
                        btn.active_fingers.add(finger_id)
                    else:
                        btn.active_fingers.discard(finger_id)
            if player and not is_touch and not touch_active and not any(b.active_fingers for b in touch_buttons if b.rect.collidepoint(pos)):
                last_aim_world = (pos[0] + camera.x, pos[1] + camera.y)

    def handle_pointer_up(finger_id, pos=None):
        nonlocal mouse_held
        aim_joystick.release(finger_id)
        for btn in touch_buttons:
            btn.active_fingers.discard(finger_id)
        if finger_id == "mouse":
            mouse_held = False

    touch_active = False

    while True:
        target_fps = progress["fps"]
        dt = min(0.05, clock.tick(target_fps) / 1000.0)
        status_timer = max(0.0, status_timer - dt)
        gcfg = GRAPHICS_CFG[progress["graphics"]]
        raw_mouse = pygame.mouse.get_pos()
        mouse_pos = screen_to_game_pos(raw_mouse[0], raw_mouse[1])

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.VIDEORESIZE:
                disp_w, disp_h = max(1, event.w), max(1, event.h)
                screen = pygame.display.set_mode((disp_w, disp_h), pygame.RESIZABLE)
                vp_scale, vp_w, vp_h, vp_ox, vp_oy = compute_viewport(disp_w, disp_h)

            elif event.type == pygame.FINGERDOWN:
                touch_active = True
                pos = finger_to_game_pos(event.x, event.y)
                handle_pointer_down(f"f_{event.finger_id}", pos)

            elif event.type == pygame.FINGERMOTION:
                touch_active = True
                pos = finger_to_game_pos(event.x, event.y)
                handle_pointer_move(f"f_{event.finger_id}", pos)

            elif event.type == pygame.FINGERUP:
                handle_pointer_up(f"f_{event.finger_id}")

            elif event.type == pygame.MOUSEWHEEL and state == "playing" and player:
                player.switch_weapon(-1 if event.y > 0 else 1, MAPS[selected_map]["weapons"])

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if touch_active or getattr(event, "touch", False):
                    continue
                if event.button == 1:
                    handle_pointer_down("mouse", mouse_pos)
                elif event.button == 3 and state == "playing" and player:
                    player.try_web_swing((mouse_pos[0] + camera.x, mouse_pos[1] + camera.y), walls, one_ways, enemies, particles, floating_texts, sfx, gcfg)

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    handle_pointer_up("mouse")
                elif event.button == 3 and player:
                    player.release_web(jump_boost=False)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_t:
                    show_touch_controls = not show_touch_controls
                elif state == "settings":
                    if event.key == pygame.K_ESCAPE:
                        state = prev_state
                elif state == "select_char":
                    if event.unicode in CHARACTERS:
                        k = event.unicode
                        if k in progress["owned_chars"]:
                            selected_char = k
                            progress["selected_char"] = k
                            save_progress(progress)
                        elif progress["coins"] >= CHARACTERS[k]["cost"]:
                            progress["coins"] -= CHARACTERS[k]["cost"]
                            progress["owned_chars"].append(k)
                            selected_char = k
                            progress["selected_char"] = k
                            save_progress(progress)
                            sfx.play("pickup")
                    elif event.key == pygame.K_RETURN:
                        state = "select_map"
                elif state == "select_map":
                    if pygame.K_1 <= event.key <= pygame.K_9:
                        idx = event.key - pygame.K_1
                        if idx + 1 <= progress["unlocked_stage"]:
                            selected_map = MAP_ORDER[idx]
                    elif event.key == pygame.K_0:
                        if 10 <= progress["unlocked_stage"]:
                            selected_map = MAP_ORDER[9]
                    elif event.key == pygame.K_RETURN:
                        start_game()
                elif state == "playing" and player:
                    if event.key in (pygame.K_p, pygame.K_ESCAPE):
                        state = "paused"
                    elif event.key in (pygame.K_w, pygame.K_UP, pygame.K_SPACE):
                        player.try_jump(particles, gcfg)
                    elif event.key == pygame.K_r:
                        player.start_reload(sfx)
                    elif event.key == pygame.K_q:
                        player.switch_weapon(-1, MAPS[selected_map]["weapons"])
                    elif event.key == pygame.K_e:
                        player.switch_weapon(1, MAPS[selected_map]["weapons"])
                    elif event.key == pygame.K_z:
                        player.use_skill_overdrive(floating_texts, sfx)
                    elif event.key == pygame.K_x:
                        player.use_skill_heal(floating_texts, sfx)
                    elif event.key == pygame.K_c:
                        player.use_skill_strike(enemies, crates, barrels, particles, floating_texts, shake, sfx, strike_zones, gcfg)
                    elif event.key == pygame.K_v:
                        player.try_web_swing((mouse_pos[0] + camera.x, mouse_pos[1] + camera.y), walls, one_ways, enemies, particles, floating_texts, sfx, gcfg)
                    elif pygame.K_1 <= event.key <= pygame.K_6:
                        idx = event.key - pygame.K_1
                        allowed = MAPS[selected_map]["weapons"]
                        if idx < len(allowed):
                            player.set_weapon(allowed[idx])
                elif state == "paused" and event.key in (pygame.K_p, pygame.K_ESCAPE):
                    state = "playing"
                elif state in ("paused", "gameover") and event.key == pygame.K_r:
                    start_game()
            elif event.type == pygame.KEYUP and event.key == pygame.K_v and player:
                player.release_web(jump_boost=False)

        shake.update(dt)
        ox, oy = shake.offset()
        world_surf = pygame.Surface((WIDTH, HEIGHT))
        btn_map = {b.action: b for b in touch_buttons}

        if state == "settings":
            world_surf.fill((18, 22, 34))
            t = big_font.render("SETTINGS", True, WHITE)
            world_surf.blit(t, t.get_rect(center=(WIDTH // 2, 68)))

            world_surf.blit(hud_font.render(f"FPS: {progress['fps']}", True, CYAN), (195, 156))
            for i, fps_val in enumerate(FPS_OPTIONS):
                r = pygame.Rect(195 + i * 180, 190, 160, 50)
                active = progress["fps"] == fps_val
                pygame.draw.rect(world_surf, GREEN if active else (45, 56, 76), r, border_radius=12)
                pygame.draw.rect(world_surf, WHITE if active else GRAY, r, 2, border_radius=12)
                lbl = hud_font.render(f"{fps_val}", True, BLACK if active else WHITE)
                world_surf.blit(lbl, lbl.get_rect(center=r.center))

            world_surf.blit(hud_font.render(f"Graphics: {progress['graphics']}", True, YELLOW), (195, 272))
            for i, g_name in enumerate(GRAPHICS_MODES):
                r = pygame.Rect(195 + i * 180, 305, 160, 50)
                active = progress["graphics"] == g_name
                pygame.draw.rect(world_surf, ORANGE if active else (45, 56, 76), r, border_radius=12)
                pygame.draw.rect(world_surf, WHITE if active else GRAY, r, 2, border_radius=12)
                lbl = font.render(g_name, True, BLACK if active else WHITE)
                world_surf.blit(lbl, lbl.get_rect(center=r.center))

            world_surf.blit(hud_font.render(f"Button Size: {progress['btn_scale']:.2f}x", True, PINK), (195, 386))
            for i, b_scale in enumerate(BUTTON_SCALES):
                r = pygame.Rect(195 + i * 150, 420, 134, 50)
                active = abs(progress["btn_scale"] - b_scale) < 0.01
                pygame.draw.rect(world_surf, PINK if active else (45, 56, 76), r, border_radius=12)
                pygame.draw.rect(world_surf, WHITE if active else GRAY, r, 2, border_radius=12)
                lbl = font.render(f"{b_scale:.2f}x", True, BLACK if active else WHITE)
                world_surf.blit(lbl, lbl.get_rect(center=r.center))

            world_surf.blit(hud_font.render(f"Layout: {progress['btn_layout']}", True, GREEN), (195, 502))
            for i, l_name in enumerate(BUTTON_LAYOUTS):
                r = pygame.Rect(195 + i * 225, 535, 200, 50)
                active = progress["btn_layout"] == l_name
                pygame.draw.rect(world_surf, GREEN if active else (45, 56, 76), r, border_radius=12)
                pygame.draw.rect(world_surf, WHITE if active else GRAY, r, 2, border_radius=12)
                lbl = hud_font.render(l_name, True, BLACK if active else WHITE)
                world_surf.blit(lbl, lbl.get_rect(center=r.center))

            back_r = pygame.Rect(WIDTH // 2 - 150, 640, 300, 64)
            pygame.draw.rect(world_surf, CYAN, back_r, border_radius=14)
            world_surf.blit(hud_font.render("BACK", True, BLACK), hud_font.render("BACK", True, BLACK).get_rect(center=back_r.center))

        elif state == "select_char":
            world_surf.fill((22, 26, 38))
            t = big_font.render("Customize Character", True, WHITE)
            world_surf.blit(t, t.get_rect(center=(WIDTH // 2, 64)))
            set_btn = pygame.Rect(WIDTH - 210, 28, 175, 56)
            pygame.draw.rect(world_surf, (45, 62, 92), set_btn, border_radius=12)
            world_surf.blit(hud_font.render("SETTINGS", True, CYAN), hud_font.render("SETTINGS", True, CYAN).get_rect(center=set_btn.center))

            for i, k in enumerate(["1", "2", "3", "4", "5"]):
                cfg = CHARACTERS[k]
                owned = k in progress["owned_chars"]
                x, y = 180 + i * 230, 265
                border_col = cfg["color"] if k == selected_char else (GREEN if owned else GRAY)
                pygame.draw.rect(world_surf, border_col, (x - 85, y - 95, 170, 190), 3 if k == selected_char else 1, border_radius=12)
                draw_side_character(
                    world_surf, x, y + 6, 0, cfg["color"] if owned else GRAY, WHITE, 0, 1.45,
                    False, True, False, True, cfg["default_weapon"], expression="happy" if owned else "neutral",
                    facing_override=1, hair_style=progress["hair_style"], brow_style=progress["brow_style"], tint_style=progress["tint_style"],
                )
                lbl = hud_font.render(f"{k}. {cfg['name']}", True, WHITE)
                world_surf.blit(lbl, lbl.get_rect(center=(x, y + 64)))
                tag = "OWNED" if owned else f"{cfg['cost']}"
                tcol = GREEN if owned else (YELLOW if progress["coins"] >= cfg["cost"] else RED)
                world_surf.blit(font.render(tag, True, tcol), font.render(tag, True, tcol).get_rect(center=(x, y + 86)))

            for i, h_name in enumerate(HAIR_STYLES):
                r = pygame.Rect(180 + i * 240, 425, 200, 44)
                active = progress["hair_style"] == h_name
                pygame.draw.rect(world_surf, YELLOW if active else (45, 56, 76), r, border_radius=10)
                world_surf.blit(font.render(f"Hair: {h_name}", True, BLACK if active else WHITE), font.render(f"Hair: {h_name}", True, BLACK if active else WHITE).get_rect(center=r.center))

            for i, b_name in enumerate(BROW_STYLES):
                r = pygame.Rect(180 + i * 240, 488, 200, 44)
                active = progress["brow_style"] == b_name
                pygame.draw.rect(world_surf, ORANGE if active else (45, 56, 76), r, border_radius=10)
                world_surf.blit(font.render(f"Brow: {b_name}", True, BLACK if active else WHITE), font.render(f"Brow: {b_name}", True, BLACK if active else WHITE).get_rect(center=r.center))

            for i, t_name in enumerate(TINT_STYLES):
                r = pygame.Rect(180 + i * 240, 551, 200, 44)
                active = progress["tint_style"] == t_name
                pygame.draw.rect(world_surf, PINK if active else (45, 56, 76), r, border_radius=10)
                world_surf.blit(font.render(f"Tint: {t_name}", True, BLACK if active else WHITE), font.render(f"Tint: {t_name}", True, BLACK if active else WHITE).get_rect(center=r.center))

            nxt = pygame.Rect(WIDTH // 2 - 170, 635, 340, 68)
            pygame.draw.rect(world_surf, GREEN, nxt, border_radius=14)
            nl = hud_font.render("NEXT", True, BLACK)
            world_surf.blit(nl, nl.get_rect(center=nxt.center))
            if status_timer > 0:
                sm = hud_font.render(status_msg, True, YELLOW)
                world_surf.blit(sm, sm.get_rect(center=(WIDTH // 2, 724)))

        elif state == "select_map":
            world_surf.fill((22, 26, 38))
            t = big_font.render("Stages", True, WHITE)
            world_surf.blit(t, t.get_rect(center=(WIDTH // 2, 75)))
            set_btn = pygame.Rect(WIDTH - 210, 28, 175, 56)
            pygame.draw.rect(world_surf, (45, 62, 92), set_btn, border_radius=12)
            world_surf.blit(hud_font.render("SETTINGS", True, CYAN), hud_font.render("SETTINGS", True, CYAN).get_rect(center=set_btn.center))

            prev_btn = pygame.Rect(WIDTH // 2 - 300, 175, 130, 50)
            next_btn = pygame.Rect(WIDTH // 2 + 170, 175, 130, 50)
            pygame.draw.rect(world_surf, (65, 78, 102), prev_btn, border_radius=10)
            pygame.draw.rect(world_surf, (65, 78, 102), next_btn, border_radius=10)
            world_surf.blit(font.render("1-5", True, WHITE), font.render("1-5", True, WHITE).get_rect(center=prev_btn.center))
            world_surf.blit(font.render("6-10", True, WHITE), font.render("6-10", True, WHITE).get_rect(center=next_btn.center))

            for i in range(5):
                idx = map_scroll + i
                if idx >= len(MAP_ORDER):
                    continue
                mk = MAP_ORDER[idx]
                m = MAPS[mk]
                stage_num = idx + 1
                unlocked = stage_num <= progress["unlocked_stage"]
                y = 260 + i * 68
                rect = pygame.Rect(WIDTH // 2 - 420, y - 26, 840, 56)
                border = m["wall_top"] if mk == selected_map else (GREEN if unlocked else GRAY)
                pygame.draw.rect(world_surf, border, rect, 3 if mk == selected_map else 1, border_radius=10)
                info_txt = f"{m['name']}" if unlocked else f"LOCKED {stage_num}"
                world_surf.blit(hud_font.render(info_txt, True, WHITE if unlocked else GRAY), (rect.x + 20, rect.y + 16))

            go = pygame.Rect(WIDTH // 2 - 170, 635, 340, 66)
            pygame.draw.rect(world_surf, CYAN, go, border_radius=14)
            world_surf.blit(hud_font.render("START", True, BLACK), hud_font.render("START", True, BLACK).get_rect(center=go.center))
            if status_timer > 0:
                sm = hud_font.render(status_msg, True, RED)
                world_surf.blit(sm, sm.get_rect(center=(WIDTH // 2, 606)))

        elif state in ("playing", "stage_clear", "paused"):
            stage_cfg = MAPS[selected_map]
            extra_rects = [c.rect for c in crates if not c.destroyed] + [b.rect for b in barrels if not b.exploded]
            if state == "playing":
                keys = pygame.key.get_pressed()
                touch_left = btn_map["left"].pressed if show_touch_controls else False
                touch_right = btn_map["right"].pressed if show_touch_controls else False
                touch_down = btn_map["down"].pressed if show_touch_controls else False
                touch_fire = aim_joystick.wants_fire if show_touch_controls else False

                move_dir = (1 if (keys[pygame.K_d] or keys[pygame.K_RIGHT] or touch_right) else 0) - (1 if (keys[pygame.K_a] or keys[pygame.K_LEFT] or touch_left) else 0)
                drop_through = bool(keys[pygame.K_s] or keys[pygame.K_DOWN] or touch_down)
                mouse_fire = (mouse_held or pygame.mouse.get_pressed()[0]) and not touch_active
                key_fire = keys[pygame.K_f] or keys[pygame.K_j]
                firing = mouse_fire or key_fire or touch_fire

                aim_override = aim_joystick.angle if (show_touch_controls and aim_joystick.active) else None
                aim_target = last_aim_world if (show_touch_controls and last_aim_world and not pygame.mouse.get_focused()) else (mouse_pos[0] + camera.x, mouse_pos[1] + camera.y)
                player.update(dt, move_dir, drop_through, aim_target, firing, walls, one_ways, extra_rects, projectiles, particles, shake, ww, wh, sfx, gcfg, aim_angle_override=aim_override)
                camera.update(dt, player.x, player.y)

                for sz in strike_zones[:]:
                    sz.update(dt, enemies, crates, barrels, particles, floating_texts, shake, sfx, player, gcfg)
                    if sz.timer <= 0:
                        strike_zones.remove(sz)

                for c in crates:
                    c.update(dt)
                for b in barrels:
                    b.update(dt)
                    if b.exploded:
                        trigger_explosion(b.rect.centerx, b.rect.centery, 175, 135, enemies, crates, barrels, particles, floating_texts, shake, sfx, player, gcfg=gcfg)

                remaining_crates = []
                for c in crates:
                    if c.destroyed:
                        crate_respawn_timers.append(random.uniform(3.5, 8.0))
                    else:
                        remaining_crates.append(c)
                crates = remaining_crates

                for idx_t in range(len(crate_respawn_timers) - 1, -1, -1):
                    crate_respawn_timers[idx_t] -= dt
                    if crate_respawn_timers[idx_t] <= 0:
                        crate_respawn_timers.pop(idx_t)
                        spawn_random_crate(ww, wh, walls, one_ways, crates, barrels, player)

                barrels = [b for b in barrels if not b.exploded]

                for e in enemies[:]:
                    e.update(dt, player, walls, one_ways, extra_rects, projectiles, ww, wh)
                    if e.hp <= 0:
                        score += 350 if e.is_boss else 100
                        player.add_kill(floating_texts, sfx)
                        if random.random() < (0.85 if e.is_boss else 0.30):
                            pickups.append(Pickup(e.x, e.y, "hp"))
                        enemies.remove(e)

                for p in projectiles[:]:
                    p.update(dt)
                    if p.life <= 0 or point_hits_wall(p.x, p.y, p.radius, walls):
                        for _ in range(max(1, int(4 * gcfg["particles"]))):
                            particles.append(Particle(p.x, p.y, random.uniform(-120, 120), random.uniform(-140, 20), p.color, 3, 0.22))
                        projectiles.remove(p)
                        continue
                    hit_obj = False
                    for c in crates:
                        if segment_hits_rect(p.prev_x, p.prev_y, p.x, p.y, c.rect.inflate(p.radius, p.radius)):
                            c.take_damage(p.damage)
                            hit_obj = True
                            break
                    if not hit_obj:
                        for b in barrels:
                            if segment_hits_rect(p.prev_x, p.prev_y, p.x, p.y, b.rect.inflate(p.radius, p.radius)):
                                b.take_damage(p.damage)
                                hit_obj = True
                                break
                    if hit_obj:
                        projectiles.remove(p)
                        continue
                    if p.from_player:
                        for e in enemies:
                            er = e.body_rect().inflate(p.radius, p.radius)
                            if segment_hits_rect(p.prev_x, p.prev_y, p.x, p.y, er):
                                e.hp -= p.damage
                                e.hit_timer = 0.12
                                sfx.play("hit")
                                for _ in range(max(1, int(5 * gcfg["particles"]))):
                                    particles.append(Particle(e.x, e.y, random.uniform(-140, 140), random.uniform(-140, 40), RED, 4, 0.25))
                                floating_texts.append(FloatingText(e.x, e.y - 26, f"-{int(p.damage)}", YELLOW))
                                projectiles.remove(p)
                                break
                    else:
                        pr = player.body_rect().inflate(p.radius, p.radius)
                        if segment_hits_rect(p.prev_x, p.prev_y, p.x, p.y, pr):
                            player.take_damage(p.damage)
                            shake.add(0.25)
                            for _ in range(max(1, int(5 * gcfg["particles"]))):
                                particles.append(Particle(p.x, p.y, random.uniform(-140, 140), random.uniform(-140, 40), RED, 4, 0.25))
                            floating_texts.append(FloatingText(player.x, player.y - 34, f"-{int(p.damage)}", RED))
                            projectiles.remove(p)
                            if player.hp <= 0:
                                sfx.play("gameover")
                                state = "gameover"

                for pk in pickups[:]:
                    pk.update(dt, walls, one_ways, ww, wh)
                    if pk.life <= 0:
                        pickups.remove(pk)
                        continue
                    if math.hypot(pk.x - player.x, pk.y - player.y) <= pk.radius + player.radius + 8:
                        sfx.play("pickup")
                        player.hp = min(player.max_hp, player.hp + 30)
                        pickups.remove(pk)

                if not enemies and state == "playing":
                    score += 350 * wave
                    player.hp = min(player.max_hp, player.hp + 25)
                    player.happy_timer = 2.5
                    if wave % WAVES_PER_STAGE == 0:
                        reward = stage_cfg["coin_reward"]
                        last_reward = reward
                        progress["coins"] += reward
                        completed_stage = stage_index + 1
                        if completed_stage < 10 and progress["unlocked_stage"] < completed_stage + 1:
                            progress["unlocked_stage"] = completed_stage + 1
                        save_progress(progress)

                        stage_index = (stage_index + 1) % len(MAP_ORDER)
                        next_map_key = MAP_ORDER[stage_index]
                        stage_timer = STAGE_TRANSITION_DURATION
                        sfx.play("level_up")
                        state = "stage_clear"
                    else:
                        wave += 1
                        sfx.play("wave_clear")
                        enemies = spawn_wave(wave, ww, wh, stage_cfg)

                for pt in particles[:]:
                    pt.update(dt, walls, one_ways, wh)
                    if pt.life <= 0:
                        particles.remove(pt)
                for ft in floating_texts[:]:
                    ft.update(dt)
                    if ft.life <= 0:
                        floating_texts.remove(ft)

            elif state == "stage_clear":
                stage_timer -= dt
                for pt in particles[:]:
                    pt.update(dt, walls, one_ways, wh)
                    if pt.life <= 0:
                        particles.remove(pt)
                if stage_timer <= 0:
                    wave += 1
                    load_stage(next_map_key)
                    enemies = spawn_wave(wave, ww, wh, MAPS[next_map_key])
                    state = "playing"

            draw_map(world_surf, stage_cfg, gcfg, walls, one_ways, props, camera.x, camera.y)
            for sz in strike_zones:
                sz.draw(world_surf, camera.x, camera.y)
            for c in crates:
                c.draw(world_surf, camera.x, camera.y)
            for b in barrels:
                b.draw(world_surf, camera.x, camera.y)
            for pk in pickups:
                pk.draw(world_surf, glow, gcfg, camera.x, camera.y)
            player.draw(world_surf, glow, gcfg, font, walls, one_ways, wh, camera.x, camera.y, show_aim_line=(show_touch_controls and aim_joystick.active))
            for e in enemies:
                e.draw(world_surf, glow, gcfg, walls, one_ways, wh, camera.x, camera.y)
            for p in projectiles:
                p.draw(world_surf, glow, gcfg, camera.x, camera.y)
            for pt in particles:
                pt.draw(world_surf, camera.x, camera.y, show_casing=(gcfg["particles"] >= 0.4))
            for ft in floating_texts:
                ft.draw(world_surf, font, camera.x, camera.y)

            draw_bottom_hud(world_surf, font, player, strike_zones)
            draw_minimap(world_surf, ww, wh, walls, player, enemies, camera.x, camera.y)

            if show_touch_controls and state == "playing":
                btn_map["web"].override_label = f"{player.web_cooldown:.1f}s" if player.web_cooldown > 0 else "WEB"
                btn_map["skill_z"].override_label = f"{int(player.overdrive_timer)}s" if player.overdrive_timer > 0 else ("!" if player.skills_ready["overdrive"] else "")
                btn_map["skill_x"].override_label = f"{int(player.heal_buff_timer)}s" if player.heal_buff_timer > 0 else ("!" if player.skills_ready["heal"] else "")
                rem_c = int(strike_zones[0].timer) if strike_zones else 0
                btn_map["skill_c"].override_label = f"{rem_c}s" if rem_c > 0 else ("!" if player.skills_ready["strike"] else "")
                for b in touch_buttons:
                    b.draw(world_surf, font)
                aim_joystick.draw(world_surf, font)

            if state == "stage_clear":
                overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                overlay.fill((10, 14, 24, 155))
                world_surf.blit(overlay, (0, 0))
                t1 = big_font.render(f"STAGE CLEAR +{last_reward}", True, GREEN)
                t2 = hud_font.render(f"{max(0.0, stage_timer):.1f}s", True, YELLOW)
                world_surf.blit(t1, t1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
                world_surf.blit(t2, t2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 32)))

            if state == "paused":
                p1 = big_font.render("PAUSED", True, YELLOW)
                world_surf.blit(p1, p1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))
                res = pygame.Rect(WIDTH // 2 - 250, HEIGHT // 2 + 25, 155, 66)
                stg = pygame.Rect(WIDTH // 2 - 78, HEIGHT // 2 + 25, 156, 66)
                rst = pygame.Rect(WIDTH // 2 + 96, HEIGHT // 2 + 25, 155, 66)
                pygame.draw.rect(world_surf, GREEN, res, border_radius=12)
                pygame.draw.rect(world_surf, CYAN, stg, border_radius=12)
                pygame.draw.rect(world_surf, ORANGE, rst, border_radius=12)
                world_surf.blit(hud_font.render("RESUME", True, BLACK), hud_font.render("RESUME", True, BLACK).get_rect(center=res.center))
                world_surf.blit(hud_font.render("SETTINGS", True, BLACK), hud_font.render("SETTINGS", True, BLACK).get_rect(center=stg.center))
                world_surf.blit(hud_font.render("RESTART", True, BLACK), hud_font.render("RESTART", True, BLACK).get_rect(center=rst.center))

        elif state == "gameover":
            world_surf.fill((28, 14, 18))
            t1 = big_font.render("GAME OVER", True, RED)
            world_surf.blit(t1, t1.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 35)))
            rb = pygame.Rect(WIDTH // 2 - 170, HEIGHT // 2 + 75, 340, 72)
            pygame.draw.rect(world_surf, YELLOW, rb, border_radius=14)
            rl = hud_font.render("RESTART", True, BLACK)
            world_surf.blit(rl, rl.get_rect(center=rb.center))

        sh_x, sh_y = int(ox * vp_scale), int(oy * vp_scale)
        scaled_surf = pygame.transform.smoothscale(world_surf, (vp_w, vp_h))
        screen.fill(BLACK)
        screen.blit(scaled_surf, (vp_ox + sh_x, vp_oy + sh_y))
        pygame.display.flip()


if __name__ == "__main__":
    main()