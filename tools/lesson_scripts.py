"""lesson_scripts.py — 15 关教学视频分段解说词（中 / 英）与动作触发器

约定（与 make_lesson_video.py 配合）：
- events: {"cue": 词, "act": "step"|"move"|"view", ...}
    step: engine.demoStep() 播放引导公式的下一 token（guided 关）
    move: cube.doMove 直接转（goal 关 1A 用，free 动作）
    view: cube.rotateView 换手式转视角（peek = x,-1 看底层；home = x,1 回正）
    lead: 动作在「cue 词发音时刻」前多少秒触发
    occ:  段内第几次出现该 cue（默认 1）；重复公式步靠它区分
- 公式记法（R' / B2 / U 等）写进解说词后会被归一化为单一 token，
  step 事件的 cue 就用这个记法本身（"R'"、"B2"、"U"），occ 数同记法第几次。
- 段内 cue 只在本段词表里找；上勾下回 / 字母记法不要在同一段里混用同形词。
"""

def steps(moves, lead=0.15):
    """按段内顺序为每步生成 step 事件（cue=记法，occ=段内同记法第几次）"""
    evs, seen = [], {}
    for mv in moves:
        seen[mv] = seen.get(mv, 0) + 1
        evs.append({"cue": mv, "occ": seen[mv], "act": "step", "lead": lead})
    return evs


def mnemo(lead=0.15):
    """上勾下回 4 步（中文口诀段专用）"""
    return [{"cue": c, "act": "step", "lead": lead} for c in "上勾下回"]


def mv(tok, lead=0.25):
    """goal 关的自由动作事件：'L2' → 面 L 顺时针 180°"""
    return {"cue": tok, "act": "move", "face": tok[0],
            "dir": -1 if "'" in tok else 1,
            "turns": 2 if tok.endswith("2") else 1, "lead": lead}


def peek(cue, lead=0.1):
    return {"cue": cue, "act": "view", "arg": "peek", "lead": lead}


def home(cue, lead=0.1):
    return {"cue": cue, "act": "view", "arg": "home", "lead": lead}


def showL(cue, lead=0.15, dur=700):
    """把左面转到镜头前（转 L 层动作前必用，否则观众看不见）"""
    return {"cue": cue, "act": "view", "arg": "showL", "lead": lead, "dur": dur}


def unshowL(cue, lead=0.15, dur=700):
    return {"cue": cue, "act": "view", "arg": "unshowL", "lead": lead, "dur": dur}


def showB(cue, lead=0.25, dur=450):
    """把背面 180° 转到镜头前（转 B 层动作前必用）"""
    return {"cue": cue, "act": "view", "arg": "showB", "lead": lead, "dur": dur}


def unshowB(cue, lead=0.25, dur=450):
    return {"cue": cue, "act": "view", "arg": "unshowB", "lead": lead, "dur": dur}


def langseq(*vals, lead=0.3):
    """语言切换演示：按 seq 依次 select #lang-select"""
    return {"cue": "English", "act": "lang", "seq": list(vals), "lead": lead}


def drag(cue, lead=0.35):
    """真实鼠标拖拽转面（R 面 90° 圆弧）"""
    return {"cue": cue, "act": "drag", "lead": lead}


def scramble(cue, n=15, lead=0.3):
    return {"cue": cue, "act": "scramble", "n": n, "lead": lead}


def solve(cue, lead=0.3):
    return {"cue": cue, "act": "solve", "lead": lead}


def mode(cue, arg, lead=0.3):
    return {"cue": cue, "act": "mode", "arg": arg, "lead": lead}


def goto(cue, stage, lesson, lead=0.35):
    return {"cue": cue, "act": "lesson", "stage": stage, "lesson": lesson, "lead": lead}


def wrong(cue, face="F", lead=0.35):
    """故意走错一步（user 来源）→ 教学引擎弹红字"""
    return {"cue": cue, "act": "wrong", "face": face, "dir": 1, "lead": lead}


def undo(cue, lead=0.3):
    return {"cue": cue, "act": "undo", "lead": lead}


def demoall(cue, lead=0.3):
    return {"cue": cue, "act": "demoall", "lead": lead}


LESSONS = {
    # ── 阶段 1：顶层白色十字（flip: 白面朝上） ──
    "1A": {
        "title": "基础拼十字", "title_en": "Build the white cross",
        "stage": 0, "lesson": 0,
        "segments": [
            {"text": "这一关不限走法，拼出白色十字就过关。魔方已经翻成白面朝上。",
             "events": []},
            {"text": "看这条白棱，就躺在底层。",
             "events": [peek("看")]},
            {"text": "好，把魔方转到左边，露出左面。",
             "events": [home("好"), showL("转")]},
            {"text": "做 L2，把它整条翻上顶面。",
             "events": [mv("L2")]},
            {"text": "转回正面。再做 U，把侧面颜色对准中心块。",
             "events": [unshowL("转"), mv("U")]},
            {"text": "继续做 R2，把第二条白棱也送上来。",
             "events": [mv("R2")]},
            {"text": "做 U 一撇，微调顶面。",
             "events": [mv("U'")]},
            {"text": "最后做 F2，白色十字完成。",
             "events": [mv("F2")]},
        ],
        "segments_en": [
            {"text": "This lesson is free-form: any moves go, as long as the white cross is built. The cube is already flipped with white on top.",
             "events": []},
            {"text": "Look at this white edge, resting in the bottom layer.",
             "events": [peek("Look")]},
            {"text": "Good. Now turn the cube to the left to show the left face.",
             "events": [home("Good"), showL("turn")]},
            {"text": "Do L2 to flip it all the way up to the top.",
             "events": [mv("L2")]},
            {"text": "Turn back to the front. Then U lines its side color up with the center.",
             "events": [unshowL("Turn"), mv("U")]},
            {"text": "Keep going with R2 to lift the second white edge up.",
             "events": [mv("R2")]},
            {"text": "Do U prime to fine-tune the top face.",
             "events": [mv("U'")]},
            {"text": "Finish with F2, and the white cross is complete.",
             "events": [mv("F2")]},
        ],
    },
    "1B": {
        "title": "底层白棱送上顶面", "title_en": "Lift bottom white edges",
        "stage": 0, "lesson": 1,
        "segments": [
            {"text": "这一关，我们把躺在底层的白棱，整条送上顶面。", "events": []},
            {"text": "看这条白色棱块。白色朝下，稳稳地躺在底层。",
             "events": [{"cue": "看", "act": "view", "arg": "peek", "lead": 0.1}]},
            {"text": "看好。做 F2，它整条翻上顶面。",
             "events": [{"cue": "看", "act": "view", "arg": "home", "lead": 0.1},
                        {"cue": "做", "act": "step", "n": 1, "lead": 0.25}]},
            {"text": "再转动顶面，U。它的侧面就对准中心块了。",
             "events": [{"cue": "U", "act": "step", "n": 1, "lead": 0.15}]},
            {"text": "四条白棱都这样处理，白色十字就完成了。", "events": []},
        ],
        "segments_en": [
            {"text": "In this lesson, we lift a white edge from the bottom layer all the way up to the top.", "events": []},
            {"text": "Look at this white edge. Its white sticker faces down, resting in the bottom layer.",
             "events": [{"cue": "Look", "act": "view", "arg": "peek", "lead": 0.15}]},
            {"text": "Watch closely. Do F2, and it flips all the way to the top.",
             "events": [{"cue": "Watch", "act": "view", "arg": "home", "lead": 0.15},
                        {"cue": "Do", "act": "step", "n": 1, "lead": 0.3}]},
            {"text": "Now turn the top face, U. Its side color lines up with the center.",
             "events": [{"cue": "U", "act": "step", "n": 1, "lead": 0.15}]},
            {"text": "Do the same for all four white edges, and the white cross is complete.", "events": []},
        ],
    },
    "1C": {
        "title": "顶面翻转白棱扶正", "title_en": "Flip the twisted white edge",
        "stage": 0, "lesson": 2,
        "segments": [
            {"text": "这一关处理翻转的白棱：它已经在顶面，白色却朝侧面站着。", "events": []},
            {"text": "看这条白棱，白色没有朝上，是翻转的。", "events": []},
            {"text": "做 F，先把它推到中间层去。", "events": steps(["F"])},
            {"text": "再做 R，从侧面把它送回顶面。", "events": steps(["R"])},
            {"text": "白色扶正朝上，十字就齐了。", "events": []},
        ],
        "segments_en": [
            {"text": "This lesson fixes a twisted white edge: it is on top, but the white sticker faces sideways.", "events": []},
            {"text": "Look at this white edge. Its white does not face up — it is flipped.", "events": []},
            {"text": "Do F first, pushing it down to the middle layer.", "events": steps(["F"])},
            {"text": "Then do R to send it back up to the top from the side.", "events": steps(["R"])},
            {"text": "The white now faces up, and the cross is complete.", "events": []},
        ],
    },
    # ── 阶段 2：复原白色角块（flip: 白面朝上） ──
    "2A": {
        "title": "白色朝右（1 遍）", "title_en": "White on the right (1 rep)",
        "stage": 1, "lesson": 0,
        "segments": [
            {"text": "这一关开始拼白色角块，把整个白色层补全。", "events": []},
            {"text": "看槽位正下方的白角，白色贴纸朝右。",
             "events": [peek("看")]},
            {"text": "转到正面来。口诀：上、勾、下、回。",
             "events": [home("转")] + mnemo()},
            {"text": "白角入槽，白色层又补好了一块。", "events": []},
        ],
        "segments_en": [
            {"text": "Now we fill in the white corners to complete the whole white layer.", "events": []},
            {"text": "Look at the white corner right below its slot. Its white sticker faces right.",
             "events": [peek("Look")]},
            {"text": "Watch the front now. Chant it: up, hook, down, back. U, R, U prime, R prime.",
             "events": [home("Watch")] + steps(["U", "R", "U'", "R'"])},
            {"text": "The corner drops in, and the white layer grows.", "events": []},
        ],
    },
    "2B": {
        "title": "白色朝下（3 遍）", "title_en": "White facing down (3 reps)",
        "stage": 1, "lesson": 1,
        "segments": [
            {"text": "这一关，白角的白色贴纸朝下，正对着黄色面。", "events": []},
            {"text": "看这个白角，白色朝下。先把它的槽位转到它正上方。",
             "events": [peek("看")]},
            {"text": "转到正面。第一遍口诀：上、勾、下、回。",
             "events": [home("转")] + mnemo()},
            {"text": "第二遍，同样：上、勾、下、回。", "events": mnemo()},
            {"text": "第三遍：上、勾、下、回。白角转正，入槽。", "events": mnemo()},
            {"text": "连做三遍，白色朝下的角块就能转正归位。", "events": []},
        ],
        "segments_en": [
            {"text": "This time the white sticker of the corner faces straight down, toward the yellow center.", "events": []},
            {"text": "Look at this white corner with white facing down. Bring its slot right above it.",
             "events": [peek("Look")]},
            {"text": "Back to the front. First rep: U, R, U prime, R prime.",
             "events": [home("Back")] + steps(["U", "R", "U'", "R'"])},
            {"text": "Second rep: U, R, U prime, R prime.",
             "events": steps(["U", "R", "U'", "R'"])},
            {"text": "Third rep: U, R, U prime, R prime. The corner twists in and lands.",
             "events": steps(["U", "R", "U'", "R'"])},
            {"text": "Three reps in a row, and a white-facing-down corner is fixed and placed.", "events": []},
        ],
    },
    "2C": {
        "title": "白色朝前（逆操作）", "title_en": "White in front (inverse)",
        "stage": 1, "lesson": 2,
        "segments": [
            {"text": "这一关，白角的白色贴纸朝前，正对着自己。", "events": []},
            {"text": "看这个白角，白色朝前。把槽位转到它正上方。",
             "events": [peek("看")]},
            {"text": "转到正面。反过来打：R，U，R 一撇，U 一撇。",
             "events": [home("转")] + steps(["R", "U", "R'", "U'"])},
            {"text": "白角转正，一遍入槽。", "events": []},
        ],
        "segments_en": [
            {"text": "This time the white sticker of the corner faces front, straight at you.", "events": []},
            {"text": "Look at this white corner with white in front. Bring its slot right above it.",
             "events": [peek("Look")]},
            {"text": "Back to the front. Play the mantra backwards: R, U, R prime, U prime.",
             "events": [home("Back")] + steps(["R", "U", "R'", "U'"])},
            {"text": "The corner twists in and lands in one go.", "events": []},
        ],
    },
    # ── 阶段 3：中层棱块 ──
    "3A": {
        "title": "向右入槽（UF → FR）", "title_en": "Insert to the right (UF to FR)",
        "stage": 2, "lesson": 0,
        "segments": [
            {"text": "这一关复原中间层的棱块。先找顶层不含黄色的棱块。", "events": []},
            {"text": "看这条棱块，和正面中心块颜色对齐，摆成一个倒 T 字。", "events": []},
            {"text": "先做 U，把顶层让开。", "events": steps(["U"])},
            {"text": "做 R，U 一撇，R 一撇。右槽打开。", "events": steps(["R", "U'", "R'"])},
            {"text": "再 U 一撇，F 一撇，U，F。回位补上，棱块入槽。",
             "events": steps(["U'", "F'", "U", "F"])},
            {"text": "倒 T 字对齐，往右插，就完成了。", "events": []},
        ],
        "segments_en": [
            {"text": "Now we solve the middle layer edges. First find a top-layer edge with no yellow on it.", "events": []},
            {"text": "Line it up with the front center so it makes an upside-down T facing you.", "events": []},
            {"text": "Start with U to clear the top layer.", "events": steps(["U"])},
            {"text": "Then R, U prime, R prime. The right slot opens up.", "events": steps(["R", "U'", "R'"])},
            {"text": "Go back with U prime, F prime, U, F. The edge drops into place.",
             "events": steps(["U'", "F'", "U", "F"])},
            {"text": "Upside-down T, insert right — done.", "events": []},
        ],
    },
    "3B": {
        "title": "向左入槽（UF → FL）", "title_en": "Insert to the left (UF to FL)",
        "stage": 2, "lesson": 1,
        "segments": [
            {"text": "这一关是镜像：棱块要去左边的槽位。", "events": []},
            {"text": "同样摆好倒 T 字，面对自己。", "events": []},
            {"text": "先做 U 一撇，把顶层让开。", "events": steps(["U'"])},
            {"text": "转到左边来。L 一撇，U，L。左槽打开。",
             "events": [showL("转")] + steps(["L'", "U", "L"])},
            {"text": "转回正面。再 U，F，U 一撇，F 一撇。回位补上。",
             "events": [unshowL("转")] + steps(["U", "F", "U'", "F'"])},
            {"text": "往左插，棱块入槽。", "events": []},
        ],
        "segments_en": [
            {"text": "This is the mirror case: the edge goes into the left slot.", "events": []},
            {"text": "Set up the same upside-down T, facing you.", "events": []},
            {"text": "Start with U prime to clear the top.", "events": steps(["U'"])},
            {"text": "Swing to the left side. L prime, U, L. The left slot opens.",
             "events": [showL("Swing")] + steps(["L'", "U", "L"])},
            {"text": "Turn back to the front. U, F, U prime, F prime. The edge drops in.",
             "events": [unshowL("Turn")] + steps(["U", "F", "U'", "F'"])},
            {"text": "Insert left — done.", "events": []},
        ],
    },
    # ── 阶段 4：顶面十字 ──
    "4A": {
        "title": "一字横放（UL / UR）", "title_en": "The horizontal line (UL UR)",
        "stage": 3, "lesson": 0,
        "segments": [
            {"text": "这一关拼顶面的黄色十字。先看黄色棱块摆成什么形状。", "events": []},
            {"text": "黄色棱块排成一条横线，一字横放。", "events": []},
            {"text": "做 F，把前面立起来。", "events": steps(["F"])},
            {"text": "接着 R，U，R 一撇，U 一撇，转一圈。",
             "events": steps(["R", "U", "R'", "U'"])},
            {"text": "再做 F 一撇，压回去。", "events": steps(["F'"])},
            {"text": "黄色十字出现了。", "events": []},
        ],
        "segments_en": [
            {"text": "Now we build the yellow cross on top. First look at the yellow edges' shape.", "events": []},
            {"text": "They form one horizontal line.", "events": []},
            {"text": "Do F to stand the front face up.", "events": steps(["F"])},
            {"text": "Then R, U, R prime, U prime — a full cycle.",
             "events": steps(["R", "U", "R'", "U'"])},
            {"text": "Finish with F prime to press it back.", "events": steps(["F'"])},
            {"text": "The yellow cross appears.", "events": []},
        ],
    },
    "4B": {
        "title": "九点钟小拐弯（UB / UL）", "title_en": "The nine o'clock hook (UB UL)",
        "stage": 3, "lesson": 1,
        "segments": [
            {"text": "这一关，黄色棱块像九点钟方向的小拐弯。", "events": []},
            {"text": "公式不变，先做第一遍：F，R，U，R 一撇，U 一撇，F 一撇。",
             "events": steps(["F", "R", "U", "R'", "U'", "F'"])},
            {"text": "不转顶层，直接第二遍：F，R，U，R 一撇，U 一撇，F 一撇。",
             "events": steps(["F", "R", "U", "R'", "U'", "F'"])},
            {"text": "两遍做完，黄色十字完成。", "events": []},
        ],
        "segments_en": [
            {"text": "Here the yellow edges form a little hook pointing to nine o'clock.", "events": []},
            {"text": "Same formula, first time: F, R, U, R prime, U prime, F prime.",
             "events": steps(["F", "R", "U", "R'", "U'", "F'"])},
            {"text": "Without turning the top, run it again: F, R, U, R prime, U prime, F prime.",
             "events": steps(["F", "R", "U", "R'", "U'", "F'"])},
            {"text": "After two runs, the yellow cross is done.", "events": []},
        ],
    },
    # ── 阶段 5：复原顶面全黄 ──
    "5A": {
        "title": "右小鱼（鱼头在左前 UFL）", "title_en": "Right fish (head at UFL)",
        "stage": 4, "lesson": 0,
        "segments": [
            {"text": "这一关把顶面翻成全黄。先认形状：小鱼。", "events": []},
            {"text": "找鱼头：唯一朝前的黄色角，在左前位置。这是右小鱼。", "events": []},
            {"text": "做 R，U，R 一撇，U。", "events": steps(["R", "U", "R'", "U"])},
            {"text": "再 R，U2，R 一撇。", "events": steps(["R", "U2", "R'"])},
            {"text": "顶面全黄。", "events": []},
        ],
        "segments_en": [
            {"text": "Now we make the whole top face yellow. Recognize the shape: the little fish.", "events": []},
            {"text": "Find the fish head — the one yellow corner facing front, on the front-left. This is the right fish.", "events": []},
            {"text": "Do R, U, R prime, U.", "events": steps(["R", "U", "R'", "U"])},
            {"text": "Then R, U2, R prime.", "events": steps(["R", "U2", "R'"])},
            {"text": "The top is all yellow.", "events": []},
        ],
    },
    "5B": {
        "title": "左小鱼（鱼头在右前 UFR）", "title_en": "Left fish (head at UFR)",
        "stage": 4, "lesson": 1,
        "segments": [
            {"text": "这一关是左小鱼：鱼头在右前位置。", "events": []},
            {"text": "看准鱼头方向，做镜像公式。", "events": []},
            {"text": "转到左边来。L 一撇，U 一撇，L，U 一撇。",
             "events": [showL("转")] + steps(["L'", "U'", "L", "U'"])},
            {"text": "再 L 一撇，U2，L。", "events": steps(["L'", "U2", "L"])},
            {"text": "转回正面。顶面全黄。", "events": [unshowL("转")]},
        ],
        "segments_en": [
            {"text": "This is the left fish: the fish head sits on the front-right.", "events": []},
            {"text": "Aim the fish head carefully, then run the mirrored formula.", "events": []},
            {"text": "Swing to the left side. L prime, U prime, L, U prime.",
             "events": [showL("Swing")] + steps(["L'", "U'", "L", "U'"])},
            {"text": "Then L prime, U2, L.", "events": steps(["L'", "U2", "L"])},
            {"text": "Turn back to the front. Top all yellow.", "events": [unshowL("Turn")]},
        ],
    },
    # ── 阶段 6：顶角归位 ──
    "6A": {
        "title": "同色“眼睛”放背面 B", "title_en": "Matching eyes to the back",
        "stage": 5, "lesson": 0,
        "segments": [
            {"text": "这一关让四个顶角各归其位。先找一对同色的侧面角块，像一双眼睛。", "events": []},
            {"text": "把这双眼睛转到背面去，再转回来。",
             "events": [showB("背", lead=0.4, dur=320), unshowB("再", lead=0.1, dur=320)]},
            {"text": "R 一撇，F，R 一撇。然后转到背面，做 B2。",
             "events": steps(["R'", "F", "R'"]) +
                       [showB("转"), {"cue": "B2", "act": "step", "lead": 0.15}]},
            {"text": "转回正面。R，F 一撇，R 一撇。",
             "events": [unshowB("转")] + steps(["R", "F'", "R'"])},
            {"text": "再转到背面，做 B2。转回正面，R2。四个角各就各位。",
             "events": [showB("转"), {"cue": "B2", "act": "step", "lead": 0.15},
                        unshowB("转")] + steps(["R2"])},
        ],
        "segments_en": [
            {"text": "Now each top corner goes to its place. Find a pair of side corners with the same color — the eyes.", "events": []},
            {"text": "Turn the eyes to the back, then face front again.",
             "events": [showB("back", lead=0.4, dur=320), unshowB("then", lead=0.1, dur=320)]},
            {"text": "R prime, F, R prime. Then swing to the back for B2.",
             "events": steps(["R'", "F", "R'"]) +
                       [showB("swing"), {"cue": "B2", "act": "step", "lead": 0.15}]},
            {"text": "Back to the front. R, F prime, R prime.",
             "events": [unshowB("Back")] + steps(["R", "F'", "R'"])},
            {"text": "Again, swing to the back for B2. Back to the front, R2. "
                     "All four corners are home.",
             "events": [showB("swing"), {"cue": "B2", "act": "step", "lead": 0.15},
                        unshowB("Back")] + steps(["R2"])},
        ],
    },
    # ── 阶段 7：顶棱归位 ──
    "7A": {
        "title": "逆时针三棱换（完整面放背面 B）",
        "title_en": "Counter-clockwise 3-edge swap",
        "stage": 6, "lesson": 0,
        "segments": [
            {"text": "最后一步，调整顶层棱块的顺序。先把完整的一面转到背面，再转回来。",
             "events": [showB("背", lead=0.4, dur=320), unshowB("再", lead=0.1, dur=320)]},
            {"text": "R，U 一撇，R，U。", "events": steps(["R", "U'", "R", "U"])},
            {"text": "R，U，R，U 一撇。", "events": steps(["R", "U", "R", "U'"])},
            {"text": "R 一撇，U 一撇，R2。", "events": steps(["R'", "U'", "R2"])},
            {"text": "魔方复原，完成！", "events": []},
        ],
        "segments_en": [
            {"text": "Final step: permute the top edges. Put the finished side at the back, "
                     "then face front again.",
             "events": [showB("back", lead=0.4, dur=320), unshowB("then", lead=0.1, dur=320)]},
            {"text": "R, U prime, R, U.", "events": steps(["R", "U'", "R", "U"])},
            {"text": "R, U, R, U prime.", "events": steps(["R", "U", "R", "U'"])},
            {"text": "R prime, U prime, R2.", "events": steps(["R'", "U'", "R2"])},
            {"text": "The cube is solved. Done!", "events": []},
        ],
    },
    "7B": {
        "title": "顺时针三棱换（完整面放背面 B）",
        "title_en": "Clockwise 3-edge swap",
        "stage": 6, "lesson": 1,
        "segments": [
            {"text": "这一关是反方向的三棱换。完整的一面同样放背面，再转回来。",
             "events": [showB("背", lead=0.4, dur=320), unshowB("再", lead=0.1, dur=320)]},
            {"text": "R2，U，R，U。", "events": steps(["R2", "U", "R", "U"])},
            {"text": "R 一撇，U 一撇，R 一撇。", "events": steps(["R'", "U'", "R'"])},
            {"text": "U 一撇，R 一撇，U，R 一撇。", "events": steps(["U'", "R'", "U", "R'"])},
            {"text": "魔方复原，完成！", "events": []},
        ],
        "segments_en": [
            {"text": "Same case, opposite direction. Finished side still at the back, "
                     "then face front again.",
             "events": [showB("back", lead=0.4, dur=320), unshowB("then", lead=0.1, dur=320)]},
            {"text": "R2, U, R, U.", "events": steps(["R2", "U", "R", "U"])},
            {"text": "R prime, U prime, R prime.", "events": steps(["R'", "U'", "R'"])},
            {"text": "U prime, R prime, U, R prime.", "events": steps(["U'", "R'", "U", "R'"])},
            {"text": "Solved. Done!", "events": []},
        ],
    },
}


# ── 介绍片（非关卡）：网站功能 + 课程总览，目标时长 ~30s ──
# setup: 录制起始状态（缺省 = 教学模式 + 对应关卡）；intro 从自由模式复原态起片。
# 与 LESSONS 同构合并进 SPECS 供 make_lesson_video.py 查表。
INTROS = {
    "intro": {
        "title": "网站功能与课程总览", "title_en": "Meet CubingArc",
        "setup": {"mode": "free"},
        "style": "产品介绍旁白，热情、轻快、有感染力",
        "style_en": "Upbeat product intro voiceover: warm, clear, engaging.",
        "rate": "-4%", "rate_en": "+4%",
        "segments": [
            {"text": "欢迎来到魔方轨迹，浏览器里的 3D 魔方。",
             "events": [{"cue": "魔", "act": "view", "arg": "spin2",
                         "lead": 0.25, "dur": 700},
                        {"cue": "3D", "act": "move", "face": "R", "dir": 1,
                         "turns": 1, "lead": 0.2}]},
            {"text": "自由模式：拖拽转面，任意视角，一键打乱，智能求解自动还原。",
             "events": [drag("拖"),
                        {"cue": "视", "act": "view", "arg": "spin", "lead": 0.2, "dur": 450},
                        scramble("打"), solve("求")]},
            {"text": "层先法教学：七个阶段、十五关，从白色十字练到六面复原。",
             "events": [mode("教", "tutorial"),
                        goto("七", 2, 0), goto("关", 4, 0), goto("复", 6, 1)]},
            {"text": "每步都有校验，走错红字、可撤销；自动演示公式，通关保存进度。",
             "events": [wrong("校"), undo("撤"), demoall("演")]},
            {"text": "支持简体、繁體、English 三语。现在开启你的第一关吧！",
             "events": [langseq("zh-TW", "en", "zh-CN"), goto("第", 0, 0)]},
        ],
        "segments_en": [
            {"text": "Welcome to CubingArc — a 3D Rubik's cube in your browser.",
             "events": [{"cue": "CubingArc", "act": "view", "arg": "spin2",
                         "lead": 0.25, "dur": 700},
                        {"cue": "3D", "act": "move", "face": "R", "dir": 1,
                         "turns": 1, "lead": 0.2}]},
            {"text": "Free mode: drag faces, orbit the view, scramble, and hit solve.",
             "events": [drag("drag"),
                        {"cue": "orbit", "act": "view", "arg": "spin",
                         "lead": 0.2, "dur": 450},
                        scramble("scramble"), solve("solve")]},
            {"text": "Or take the course: seven stages, fifteen lessons, "
                     "white cross to solved.",
             "events": [mode("course", "tutorial"),
                        goto("seven", 2, 0), goto("lessons", 4, 0),
                        goto("solved", 6, 1)]},
            {"text": "Wrong moves get flagged and undone; the demo finishes the solve.",
             "events": [wrong("Wrong"), undo("undone"), demoall("demo")]},
            {"text": "Simplified or Traditional Chinese, or English — "
                     "start your first lesson now!",
             "events": [langseq("zh-CN", "zh-TW", "en"), goto("start", 0, 0)]},
        ],
    },
}
