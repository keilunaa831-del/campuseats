import streamlit as st
import streamlit.components.v1 as components
import json
import os

st.set_page_config(page_title="CampusEats", page_icon="🍢", layout="wide")

FAV_FILE = "favorites.json"

def load_favs():
    if os.path.exists(FAV_FILE):
        try:
            with open(FAV_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_favs(fav_list):
    with open(FAV_FILE, "w", encoding="utf-8") as f:
        json.dump(fav_list, f)

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #FFFDF0 0%, #FFF7D6 50%, #E8F8F5 100%);
        color: #332C1B;
    }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FFF2B2 0%, #FFE082 100%);
        border-right: 3px dashed #FFA726;
    }
    h1 {
        color: #E65100 !important;
        text-shadow: 2px 2px 0px #FFE082;
    }
    h2, h3, h4 {
        color: #D84315 !important;
    }
    .food-card {
        background-color: #FFFFFF;
        border: 3px solid #FFD54F;
        border-radius: 22px;
        padding: 18px 22px;
        margin-bottom: 12px;
        box-shadow: 0 6px 0px #FFE082, 0 8px 16px rgba(255, 160, 0, 0.1);
    }
    .badge-snack {
        display: inline-block;
        background-color: #FFF3CD;
        color: #B5651D;
        padding: 4px 14px;
        border-radius: 999px;
        font-size: 0.85rem;
        font-weight: bold;
        border: 1px solid #FFE082;
        margin-bottom: 8px;
    }
    .badge-drink {
        display: inline-block;
        background-color: #D4EDDA;
        color: #155724;
        padding: 4px 14px;
        border-radius: 999px;
        font-size: 0.85rem;
        font-weight: bold;
        border: 1px solid #C3E6CB;
        margin-bottom: 8px;
    }
    .badge-halal {
        display: inline-block;
        background-color: #D1ECF1;
        color: #0C5460;
        padding: 4px 14px;
        border-radius: 999px;
        font-size: 0.85rem;
        font-weight: bold;
        border: 1px solid #BEE5EB;
        margin-bottom: 8px;
    }
    .stButton > button {
        background: linear-gradient(90deg, #FF9800 0%, #FFB300 100%);
        color: white !important;
        border: 2px solid #F57C00;
        border-radius: 999px;
        padding: 6px 20px;
        font-weight: bold;
        box-shadow: 0 4px 0px #F57C00;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #FB8C00 0%, #FFA000 100%);
        color: white !important;
    }
    button[data-baseweb="tab"] {
        background-color: #FFF8E1 !important;
        border-radius: 14px 14px 0 0 !important;
        padding: 10px 18px !important;
        margin-right: 6px !important;
        border: 2px solid #FFD54F !important;
    }
    button[data-baseweb="tab"] p {
        color: #E65100 !important;
        font-weight: bold !important;
        font-size: 1rem !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #FF9800 !important;
        border-color: #F57C00 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] p {
        color: #FFFFFF !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("🍢 CampusEats: Campus Food Recommendation System (校園美食推薦系統)")
st.markdown("💛 **Find bright, tasty street food & drinks near campus! / 尋找校園周邊超人氣美食與飲品！** 💛")
st.divider()

DATA = [
    {"id": 1, "emoji": "🐙", "short": "🐙 Takoyaki", "name": "Osaka Takoyaki 日式章魚燒", "cat": "Snacks 夜市小吃", "badge": "badge-snack", "price": 65, "dist": 3, "rate": 4.8, "rev": "Crispy outside, soft inside! 外酥內軟！"},
    {"id": 2, "emoji": "🍹", "short": "🍹 Fruit Juice", "name": "Fresh Fruit Juice 現打果汁", "cat": "Drinks 飲料果汁", "badge": "badge-drink", "price": 55, "dist": 2, "rate": 4.7, "rev": "100% real fruit, super fresh! 真材實料！"},
    {"id": 3, "emoji": "🦀", "short": "🦀 Crabstick", "name": "King Crabstick 炙燒蟹肉棒", "cat": "Snacks 夜市小吃", "badge": "badge-snack", "price": 80, "dist": 4, "rate": 4.9, "rev": "Mentaiko flavor is the best! 明太子超讚！"},
    {"id": 4, "emoji": "🍗", "short": "🍗 Fried Chicken", "name": "Crispy Fried Chicken 黃金炸雞", "cat": "Snacks 夜市小吃", "badge": "badge-snack", "price": 90, "dist": 4, "rate": 4.8, "rev": "Super crispy and juicy! 外皮酥脆多汁！"},
    {"id": 5, "emoji": "🧋", "short": "🧋 Bubble Tea", "name": "Bubble Tea Lab 珍珠奶茶", "cat": "Drinks 飲料果汁", "badge": "badge-drink", "price": 65, "dist": 2, "rate": 4.8, "rev": "Chewy boba right by the gate! 珍珠超Q彈！"},
    {"id": 6, "emoji": "🥙", "short": "🥙 Halal Kebab", "name": "Halal Kebab 清真沙威瑪", "cat": "Halal 清真料理", "badge": "badge-halal", "price": 110, "dist": 6, "rate": 4.7, "rev": "Filling & Halal-friendly! 份量十足又清真！"},
]

if "fav" not in st.session_state:
    st.session_state.fav = load_favs()

if "trigger_hearts" not in st.session_state:
    st.session_state.trigger_hearts = False

if st.session_state.trigger_hearts:
    components.html("""
    <script>
        const parentDoc = window.parent.document;
        const icons = ['❤️', '🧡', '💛', '🥰', '✨', '💕'];
        for (let i = 0; i < 35; i++) {
            setTimeout(() => {
                const el = parentDoc.createElement('div');
                el.innerText = icons[Math.floor(Math.random() * icons.length)];
                el.style.position = 'fixed';
                el.style.bottom = '-40px';
                el.style.left = (Math.random() * 85 + 5) + 'vw';
                el.style.fontSize = (Math.random() * 26 + 22) + 'px';
                el.style.zIndex = '999999';
                el.style.pointerEvents = 'none';
                el.style.transition = 'transform 1.8s ease-out, opacity 1.8s ease-out';
                parentDoc.body.appendChild(el);
                requestAnimationFrame(() => {
                    el.style.transform = `translateY(-105vh) translateX(${(Math.random() - 0.5) * 180}px) rotate(${(Math.random() - 0.5) * 80}deg)`;
                    el.style.opacity = '0';
                });
                setTimeout(() => el.remove(), 1900);
            }, i * 35);
        }
    </script>
    """, height=0)
    st.session_state.trigger_hearts = False

st.sidebar.header("🍋 Filters 智慧篩選")
budget = st.sidebar.slider("💰 Max Budget 最高預算 (NTD)", 50, 150, 120, 5)
dist = st.sidebar.slider("🚶 Max Distance 最遠距離 (mins)", 1, 10, 8)
all_cats = ["Snacks 夜市小吃", "Drinks 飲料果汁", "Halal 清真料理"]
cats = st.sidebar.multiselect("🍴 Category 分類", all_cats, default=all_cats)

items = [x for x in DATA if x["price"] <= budget and x["dist"] <= dist and x["cat"] in cats]

tab1, tab2, tab3 = st.tabs([
    "🍽️ 1. Discover 探索美食",
    "🎡 2. Spin the Wheel 美食轉盤",
    f"❤️ 3. Favorites 我的最愛 ({len(st.session_state.fav)})"
])

with tab1:
    st.caption(f"✨ Showing {len(items)} spots / 共 {len(items)} 間推薦美食")
    cols = st.columns(2)
    for i, x in enumerate(items):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="food-card">
                <span class="{x['badge']}">{x['cat']}</span>
                <h3>{x['emoji']} {x['name']}</h3>
                <p>⭐ <b>{x['rate']}</b> &nbsp;|&nbsp; 💰 <b>${x['price']} NTD</b> &nbsp;|&nbsp; 🚶 <b>{x['dist']} mins</b></p>
                <p style="color:#635338; font-size:0.92rem;">💬 "{x['rev']}"</p>
            </div>
            """, unsafe_allow_html=True)
            is_fav = x["id"] in st.session_state.fav
            btn_label = "💔 Remove 取消收藏" if is_fav else "❤️ Save to Favorites 收藏"
            if st.button(btn_label, key=f"f{x['id']}"):
                if is_fav:
                    st.session_state.fav.remove(x["id"])
                    st.toast("💔 Removed from favorites!")
                else:
                    st.session_state.fav.append(x["id"])
                    st.session_state.trigger_hearts = True
                    st.toast("❤️ Saved! / 已加入我的最愛 ✨")
                save_favs(st.session_state.fav)
                st.rerun()

with tab2:
    st.subheader("🎡 Spin the Wheel! 隨機美食轉盤")
    st.write("🔊 Turn on your volume for suspenseful ticking & winning fanfare! / 開啟音量享受轉盤音效與驚喜！")
    if not items:
        st.warning("No items match your current filter! / 目前篩選條件下沒有美食可抽籤。")
    else:
        wheel_items_json = json.dumps(items)
        wheel_html = f"""
        <div style="display:flex; flex-direction:column; align-items:center; font-family:sans-serif; padding:10px;">
            <div style="position:relative; width:360px; height:360px;">
                <div style="position:absolute; top:-16px; left:50%; transform:translateX(-50%); z-index:10;
                            width:0; height:0; border-left:18px solid transparent; border-right:18px solid transparent;
                            border-top:34px solid #E65100; filter:drop-shadow(0 3px 3px rgba(0,0,0,0.3));"></div>
                <canvas id="wheelCanvas" width="360" height="360" style="border-radius:50%; box-shadow:0 10px 25px rgba(230,81,0,0.25); border:6px solid #FF9800; background:white;"></canvas>
            </div>
            <button id="spinBtn" onclick="startSpin()" style="
                margin-top:20px; background:linear-gradient(90deg, #FF9800, #FFB300); color:white;
                border:3px solid #E65100; border-radius:999px; padding:12px 34px; font-size:18px;
                font-weight:bold; cursor:pointer; box-shadow:0 5px 0px #E65100; transition:0.1s;">
                🎲 SPIN THE WHEEL! 開始轉盤
            </button>
            <div id="resultBox" style="
                margin-top:18px; padding:14px 24px; border-radius:18px; background:#FFF8E1;
                border:3px solid #FFD54F; color:#D84315; font-size:18px; font-weight:bold;
                text-align:center; min-height:28px; display:none; box-shadow:0 4px 12px rgba(0,0,0,0.08);">
            </div>
        </div>

        <script>
            const items = {wheel_items_json};
            const colors = ['#FFD54F', '#A5D6A7', '#80DEEA', '#FFCC80', '#FFF59D', '#B2DFDB'];
            const canvas = document.getElementById('wheelCanvas');
            const ctx = canvas.getContext('2d');
            const num = items.length;
            const arc = (2 * Math.PI) / num;
            let currentAngle = 0;
            let isSpinning = false;
            let lastSector = -1;

            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            let audioCtx = null;

            function playTick() {{
                if (!audioCtx) audioCtx = new AudioCtx();
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.type = 'triangle';
                osc.frequency.setValueAtTime(650, audioCtx.currentTime);
                osc.frequency.exponentialRampToValueAtTime(220, audioCtx.currentTime + 0.045);
                gain.gain.setValueAtTime(0.25, audioCtx.currentTime);
                gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.045);
                osc.connect(gain);
                gain.connect(audioCtx.destination);
                osc.start();
                osc.stop(audioCtx.currentTime + 0.05);
            }}

            function playWin() {{
                if (!audioCtx) audioCtx = new AudioCtx();
                const notes = [523.25, 659.25, 783.99, 1046.50];
                notes.forEach((freq, idx) => {{
                    const osc = audioCtx.createOscillator();
                    const gain = audioCtx.createGain();
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(freq, audioCtx.currentTime + idx * 0.11);
                    gain.gain.setValueAtTime(0.28, audioCtx.currentTime + idx * 0.11);
                    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + idx * 0.11 + 0.35);
                    osc.connect(gain);
                    gain.connect(audioCtx.destination);
                    osc.start(audioCtx.currentTime + idx * 0.11);
                    osc.stop(audioCtx.currentTime + idx * 0.11 + 0.36);
                }});
            }}

            function drawWheel() {{
                ctx.clearRect(0, 0, 360, 360);
                for (let i = 0; i < num; i++) {{
                    const angle = currentAngle + i * arc;
                    ctx.beginPath();
                    ctx.fillStyle = colors[i % colors.length];
                    ctx.moveTo(180, 180);
                    ctx.arc(180, 180, 174, angle, angle + arc);
                    ctx.lineTo(180, 180);
                    ctx.fill();
                    ctx.lineWidth = 2;
                    ctx.strokeStyle = '#FFFFFF';
                    ctx.stroke();

                    ctx.save();
                    ctx.translate(180, 180);
                    ctx.rotate(angle + arc / 2);
                    ctx.textAlign = 'right';
                    ctx.fillStyle = '#3E2723';
                    ctx.font = 'bold 14px sans-serif';
                    ctx.fillText(items[i].short, 155, 5);
                    ctx.restore();
                }}
                ctx.beginPath();
                ctx.arc(180, 180, 26, 0, 2 * Math.PI);
                ctx.fillStyle = '#FF9800';
                ctx.fill();
                ctx.lineWidth = 4;
                ctx.strokeStyle = '#FFFFFF';
                ctx.stroke();
            }}

            function startSpin() {{
                if (isSpinning) return;
                if (!audioCtx) audioCtx = new AudioCtx();
                if (audioCtx.state === 'suspended') audioCtx.resume();

                isSpinning = true;
                document.getElementById('spinBtn').disabled = true;
                document.getElementById('resultBox').style.display = 'none';

                const spinDuration = 4200;
                const totalRotation = (Math.PI * 2 * (6 + Math.random() * 4));
                const startAngle = currentAngle;
                const startTime = performance.now();

                function animate(now) {{
                    const elapsed = now - startTime;
                    const progress = Math.min(elapsed / spinDuration, 1);
                    const ease = 1 - Math.pow(1 - progress, 3);
                    currentAngle = startAngle + totalRotation * ease;
                    drawWheel();

                    const normAngle = (1.5 * Math.PI - (currentAngle % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
                    const currentSector = Math.floor(normAngle / arc) % num;
                    if (currentSector !== lastSector) {{
                        playTick();
                        lastSector = currentSector;
                    }}

                    if (progress < 1) {{
                        requestAnimationFrame(animate);
                    }} else {{
                        isSpinning = false;
                        document.getElementById('spinBtn').disabled = false;
                        playWin();
                        const winner = items[currentSector];
                        const resBox = document.getElementById('resultBox');
                        resBox.style.display = 'block';
                        resBox.innerHTML = `🎉 Today's Lucky Pick 今日幸運推薦:<br><span style="font-size:22px; color:#E65100;">${{winner.emoji}} ${{winner.name}}</span><br>💰 $${{winner.price}} NTD &nbsp;|&nbsp; 🚶 ${{winner.dist}} mins walk`;
                    }}
                }}
                requestAnimationFrame(animate);
            }}

            drawWheel();
        </script>
        """
        components.html(wheel_html, height=540)

with tab3:
    st.subheader("❤️ My Saved Favorites 我的最愛清單")
    favs = [x for x in DATA if x["id"] in st.session_state.fav]
    if not favs:
        st.info("💛 No favorites saved yet. Go to Tab 1 and click 'Save to Favorites'! / 尚未收藏任何美食。")
    for x in favs:
        st.markdown(f"""
        <div class="food-card">
            <h4>❤️ {x['emoji']} {x['name']}</h4>
            <p><span class="{x['badge']}">{x['cat']}</span> &nbsp; 💰 <b>${x['price']} NTD</b> &nbsp;|&nbsp; 🚶 <b>{x['dist']} mins</b> &nbsp;|&nbsp; ⭐ <b>{x['rate']}</b></p>
        </div>
        """, unsafe_allow_html=True)