# RENPY_GAME/game/characters.rpy — пример таблицы говорящих (шаблон).
# Код speaking role — префикс имени голоса ch<N>_<code>_<NNN>.
# Имена и цвета ниже — пример из ZnT; для другой новеллы замените их
# по TRANSLATION/dictionary.md и TRANSLATION/addresses.md.
# Нового говорящего сначала регистрируют здесь, и только потом пишут реплики.

# --- Пример: два speaking role -----------------------------------------
define s = Character(_("Saito"),          color="#3874a3")
define l = Character(_("Louise"),         color="#fd7589")
# Part 1_1: new speaking roles (PROVISIONAL codes/colors, see WORKFLOW/reports/log.md)
define unk = Character(_("???"),          color="#888888")
define k = Character(_("Kirche"),         color="#e36566")
define tf = Character(_("Tiffania"),      color="#9ad0c7")
define m = Character(_("Montmorency"),    color="#c8a2c8")
define c = Character(_("Cattleya"),       color="#f0c080")
# Part 2_1: new speaking roles (PROVISIONAL codes/colors, see WORKFLOW/reports/log.md)
define si = Character(_("Siesta"),        color="#c0b7a0")
define e = Character(_("Éléonore"),       color="#7fa8c9")
define g = Character(_("Guiche"),         color="#a58fd0")
define t = Character(_("Tabitha"),        color="#8fae9f")
# Part 3_1: new speaking roles (PROVISIONAL codes/colors, see WORKFLOW/reports/log.md)
define h = Character(_("Henrietta"),      color="#d98aa0")
define il = Character(_("Irukukuu"),      color="#9ad0a0")
define mk = Character(_("Monkey"),        color="#b0a080")
# Part 3_3: disp="dragon" (events_full 4417/4456/4615/4720) — Irukukuu in dragon form; code/color PROVISIONAL
define dr = Character(_("Dragon"),        color="#a0b070")
# Part 6_1: dispname "校内放送" (school PA announcement) with Tiffania's voice track;
# code/color PROVISIONAL, registered per voice-workflow §4.3.
define pa = Character(_("PA Announcement"), color="#a0b0b0")

# Мысли — не DISPNAME: определяются по форме строки (в скобках / без name box).
define th = Character(None,
    what_italic=True,
    what_color="#3874a3",
    window_style='thought_window'
)

# Реестр сущностей для portrait/sprite choice.
# Пустые значения — явное «нет зарегистрированного ассета», а не догадка;
# имя ассета заполняется только по справочнику image id → имя.
# Ключи `portrait_choice` / `sprite_choice` — нормальные имена проекта.
define char_data = {
    "saito": {
        "name": "Saito", "color": "#3874a3",
        "description": "Пример: JA-имя speaking role; voice-диапазон — из профиля проекта.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "louise": {
        "name": "Louise", "color": "#fd7589",
        "description": "Пример: JA-имя speaking role; voice-диапазон — из профиля проекта.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "thoughts": {
        "name": "Thoughts", "color": "#3874a3",
        "description": "Мысли (в скобках / без name box), не DISPNAME.",
        "portrait_choice": "", "sprite_choice": "",
    },
    # Part 1_1 (PROVISIONAL: ассеты портретов/спрайтов не доказаны источником)
    "unknown": {
        "name": "???", "color": "#888888",
        "description": "？？？ до узнавания персонажа (disp в events_full = ルイズ).",
        "portrait_choice": "", "sprite_choice": "",
    },
    "kirche": {
        "name": "Kirche", "color": "#e36566",
        "description": "キュルケ; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "tiffania": {
        "name": "Tiffania", "color": "#9ad0c7",
        "description": "ティファニア; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "montmorency": {
        "name": "Montmorency", "color": "#c8a2c8",
        "description": "モンモランシー; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "cattleya": {
        "name": "Cattleya", "color": "#f0c080",
        "description": "カトレア; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    # Part 2_1 (PROVISIONAL: ассеты портретов/спрайтов не доказаны источником)
    "siesta": {
        "name": "Siesta", "color": "#c0b7a0",
        "description": "シエスタ; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "eleonore": {
        "name": "Éléonore", "color": "#7fa8c9",
        "description": "エレオノール; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "guiche": {
        "name": "Guiche", "color": "#a58fd0",
        "description": "ギーシュ; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "tabitha": {
        "name": "Tabitha", "color": "#8fae9f",
        "description": "タバサ; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    # Part 3_1 (PROVISIONAL: ассеты портретов/спрайтов не доказаны источником)
    "henrietta": {
        "name": "Henrietta", "color": "#d98aa0",
        "description": "アンリエッタ; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "ilukukuu": {
        "name": "Irukukuu", "color": "#9ad0a0",
        "description": "イルククゥ; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    "monkey": {
        "name": "Monkey", "color": "#b0a080",
        "description": "サル; код PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
    # Part 3_3 (PROVISIONAL: disp name of il in dragon form; no portrait/sprite asset)
    "dragon": {
        "name": "Dragon", "color": "#a0b070",
        "description": "ドラゴン (disp for イルククゥ); код/цвет PROVISIONAL.",
        "portrait_choice": "", "sprite_choice": "",
    },
}

# Part 10_2: new speaking roles (PROVISIONAL codes/colors, see WORKFLOW/reports/log.md)
define ga = Character(_("Guard A"), color="#a0a0a0")
define gb = Character(_("Guard B"), color="#a0a0a0")
define nb = Character(_("Noble"), color="#b0a090")

# Chapter 20: new speaking roles (codes/colors PROVISIONAL; names per dictionary.md)
define df = Character(_("Derflinger"), color="#a0a080")
define co = Character(_("Colbert"),    color="#c9a07f")
define os = Character(_("Osmond"),     color="#b8a8c8")
# Chapter 20: PROVISIONAL romanizations (no dictionary entry): リーヴル, テクスト (penguin familiar)
define riv = Character(_("Rivel"),     color="#8fb0c0")
define tex = Character(_("Texte"),     color="#b0a090")
# Chapter 28: new speaking role (market shopkeeper, JA おじさん); code/name PROVISIONAL.
define om = Character(_("Shopkeeper"), color="#a08060")
# Chapter 28: new speaking role (PROVISIONAL code/color; JA おじさん, market shopkeeper)
define om = Character(_("Shopkeeper"), color="#a09070")
# Chapter 29: new speaking role (PROVISIONAL code/color; JA ダンプリメ, will of the books)
define d = Character(_("Dampleme"), color="#b0a070")
# Chapter 30: new speaking role (PROVISIONAL code/color; JA 子供, a street kid in scene 0330)
define ch = Character(_("Child"), color="#c0b090")
