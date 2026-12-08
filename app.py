import streamlit as st
import streamlit.components.v1 as components
import json, os, urllib.parse

st.set_page_config(page_title="CampusEats", page_icon="🍢", layout="wide")
FAV_FILE = "favorites.json"

def load_favs():
    if os.path.exists(FAV_FILE):
        try:
            with open(FAV_FILE, "r", encoding="utf-8") as f: return json.load(f)
        except: return []
    return []

def save_favs(fav_list):
    with open(FAV_FILE, "w", encoding="utf-8") as f: json.dump(fav_list, f)

LANGS = {
    "🇺🇸 English": {
        "title": "🍢 CampusEats: Multilingual Campus Food Guide",
        "sub": "💛 Discover tasty street food & drinks near Feng Chia University! 💛",
        "filt": "🍋 Smart Filters", "bud": "💰 Max Budget (NTD)", "dist": "🚶 Max Walk (mins)",
        "cat": "🍴 Category", "diet": "🥗 Dietary Filter",
        "diet_opts": ["All", "Halal / No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Discover", "🎡 2. Spin the Wheel", "❤️ 3. Favorites", "➕ 4. Add Spot"],
        "show": "✨ Showing {n} spots", "sort": "🔃 Sort",
        "sort_opts": ["⭐ Highest Rated", "💰 Lowest Price", "🚶 Closest"],
        "map": "📍 Google Maps", "save": "❤️ Save", "rem": "💔 Remove",
        "t_save": "❤️ Saved to Favorites! ✨", "t_rem": "💔 Removed!",
        "w_title": "🎡 Spin the Wheel! Random Food Picker",
        "w_desc": "🔊 Turn on volume for suspenseful ticking & winning fanfare!",
        "w_btn": "🎲 SPIN NOW!", "w_win": "🎉 Today's Lucky Pick:",
        "none": "No spots match your current filters!",
        "f_title": "❤️ My Saved Favorites", "f_empty": "💛 No favorites yet. Save some from Tab 1!",
        "a_title": "➕ Recommend a Campus Spot", "a_desc": "Share your favorite food near campus!",
        "fn": "Food / Stall Name", "fc": "Category", "fd": "Dietary Tag",
        "fp": "Price (NTD)", "fw": "Walk (mins)", "fr": "What is this food & review?",
        "fsub": "🚀 Add Spot", "fok": "✅ Added! Check Tab 1 or the Wheel!"
    },
    "🇹🇼 繁體中文": {
        "title": "🍢 CampusEats：校園多語言美食推薦系統",
        "sub": "💛 尋找逢甲大學周邊超人氣美食與飲品！ 💛",
        "filt": "🍋 智慧篩選", "bud": "💰 最高預算 (NTD)", "dist": "🚶 最遠步行 (分鐘)",
        "cat": "🍴 美食分類", "diet": "🥗 飲食偏好",
        "diet_opts": ["全部 (All)", "Halal / No Pork 清真無豬肉", "Vegetarian 素食"],
        "tabs": ["🍽️ 1. 探索美食", "🎡 2. 美食轉盤", "❤️ 3. 我的最愛", "➕ 4. 推薦美食"],
        "show": "✨ 共顯示 {n} 間推薦美食", "sort": "🔃 排序",
        "sort_opts": ["⭐ 最高評分", "💰 最低價格", "🚶 最近距離"],
        "map": "📍 Google 地圖", "save": "❤️ 收藏", "rem": "💔 取消",
        "t_save": "❤️ 已加入我的最愛！ ✨", "t_rem": "💔 已取消收藏！",
        "w_title": "🎡 幸運美食大轉盤！",
        "w_desc": "🔊 開啟音量享受緊張刺激的轉盤音效與中獎音樂！",
        "w_btn": "🎲 開始轉盤！", "w_win": "🎉 今日幸運推薦：",
        "none": "目前篩選條件下沒有符合的美食！",
        "f_title": "❤️ 我的最愛美食清單", "f_empty": "💛 尚未收藏任何美食，快去第一頁收藏吧！",
        "a_title": "➕ 推薦校園周邊新美食", "a_desc": "把你的逢甲口袋名單分享給全班同學！",
        "fn": "美食 / 攤位名稱", "fc": "分類", "fd": "飲食標籤",
        "fp": "價格 (NTD)", "fw": "步行 (分鐘)", "fr": "食物介紹與評價",
        "fsub": "🚀 新增美食", "fok": "✅ 新增成功！快去探索美食或轉盤看看！"
    },
    "🇮🇩 Bahasa Indonesia": {
        "title": "🍢 CampusEats: Panduan Kuliner Kampus Multibahasa",
        "sub": "💛 Temukan jajanan & minuman enak di sekitar Universitas Feng Chia! 💛",
        "filt": "🍋 Filter Pintar", "bud": "💰 Budget Maks (NTD)", "dist": "🚶 Jalan Kaki Maks (menit)",
        "cat": "🍴 Kategori", "diet": "🥗 Filter Diet",
        "diet_opts": ["Semua (All)", "Halal / No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Jelajahi", "🎡 2. Putar Roda", "❤️ 3. Favorit", "➕ 4. Tambah Menu"],
        "show": "✨ Menampilkan {n} tempat makan", "sort": "🔃 Urutkan",
        "sort_opts": ["⭐ Rating Tertinggi", "💰 Harga Termurah", "🚶 Terdekat"],
        "map": "📍 Google Maps", "save": "❤️ Simpan", "rem": "💔 Hapus",
        "t_save": "❤️ Tersimpan di Favorit! ✨", "t_rem": "💔 Dihapus dari Favorit!",
        "w_title": "🎡 Spin the Wheel! Roda Keberuntungan",
        "w_desc": "🔊 Nyalakan volume untuk efek suara detak & fanfare kemenangan!",
        "w_btn": "🎲 PUTAR RODA!", "w_win": "🎉 Pilihan Beruntung Hari Ini:",
        "none": "Tidak ada makanan yang cocok dengan filter!",
        "f_title": "❤️ Daftar Favorit Saya", "f_empty": "💛 Belum ada favorit. Simpan dulu di Tab 1!",
        "a_title": "➕ Rekomendasikan Kuliner Baru", "a_desc": "Bagikan makanan favoritmu ke teman sekelas!",
        "fn": "Nama Makanan / Kedai", "fc": "Kategori", "fd": "Label Diet",
        "fp": "Harga (NTD)", "fw": "Jalan Kaki (menit)", "fr": "Deskripsi makanan & ulasan",
        "fsub": "🚀 Tambah Menu", "fok": "✅ Berhasil ditambahkan! Cek Tab 1 atau Roda Putar!"
    },
    "🇰🇷 한국어": {
        "title": "🍢 CampusEats: 다국어 캠퍼스 맛집 가이드",
        "sub": "💛 펑자대학교 근처 인기 길거리 음식과 음료를 찾아보세요! 💛",
        "filt": "🍋 스마트 필터", "bud": "💰 최대 예산 (NTD)", "dist": "🚶 최대 도보 (분)",
        "cat": "🍴 카테고리", "diet": "🥗 식단 필터",
        "diet_opts": ["전체 (All)", "Halal / No Pork 할랄·무돈육", "Vegetarian 채식"],
        "tabs": ["🍽️ 1. 맛집 탐색", "🎡 2. 룰렛 돌리기", "❤️ 3. 즐겨찾기", "➕ 4. 맛집 추가"],
        "show": "✨ 총 {n}개의 맛집 표시 중", "sort": "🔃 정렬",
        "sort_opts": ["⭐ 평점 높은순", "💰 가격 낮은순", "🚶 거리 가까운순"],
        "map": "📍 Google 지도", "save": "❤️ 저장", "rem": "💔 삭제",
        "t_save": "❤️ 즐겨찾기에 저장됨! ✨", "t_rem": "💔 삭제되었습니다!",
        "w_title": "🎡 행운의 음식 룰렛!",
        "w_desc": "🔊 긴장감 넘치는 룰렛 효과음과 팡파르를 위해 소리를 켜세요!",
        "w_btn": "🎲 룰렛 돌리기!", "w_win": "🎉 오늘의 행운 추천:",
        "none": "필터 조건에 맞는 음식이 없습니다!",
        "f_title": "❤️ 저장한 맛집 목록", "f_empty": "💛 저장된 맛집이 없습니다. 첫 번째 탭에서 저장하세요!",
        "a_title": "➕ 새로운 캠퍼스 맛집 추천", "a_desc": "학교 근처 맛집을 친구들과 공유해 보세요!",
        "fn": "음식 / 가게 이름", "fc": "카테고리", "fd": "식단 태그",
        "fp": "가격 (NTD)", "fw": "도보 (분)", "fr": "음식 설명 및 리뷰",
        "fsub": "🚀 추가하기", "fok": "✅ 추가 완료! 탐색 탭이나 룰렛에서 확인하세요!"
    },
    "🇯🇵 日本語": {
        "title": "🍢 CampusEats：多言語キャンパスグルメガイド",
        "sub": "💛 逢甲大学周辺の人気ストリートフード＆ドリンクを見つけよう！ 💛",
        "filt": "🍋 スマートフィルター", "bud": "💰 最大予算 (NTD)", "dist": "🚶 最大徒歩 (分)",
        "cat": "🍴 カテゴリー", "diet": "🥗 食事フィルター",
        "diet_opts": ["すべて (All)", "Halal / No Pork ハラール・豚肉なし", "Vegetarian ベジタリアン"],
        "tabs": ["🍽️ 1. グルメを探す", "🎡 2. ルーレット", "❤️ 3. お気に入り", "➕ 4. お店を追加"],
        "show": "✨ {n} 件のおすすめを表示中", "sort": "🔃 並び替え",
        "sort_opts": ["⭐ 評価が高い順", "💰 価格が安い順", "🚶 距離が近い順"],
        "map": "📍 Googleマップ", "save": "❤️ 保存", "rem": "💔 解除",
        "t_save": "❤️ お気に入りに保存しました！ ✨", "t_rem": "💔 解除しました！",
        "w_title": "🎡 グルメ回転ルーレット！",
        "w_desc": "🔊 ドキドキの回転音とファンファーレを楽しむため音量をオンにしてね！",
        "w_btn": "🎲 ルーレットを回す！", "w_win": "🎉 今日のラッキーグルメ：",
        "none": "条件に一致するお店がありません！",
        "f_title": "❤️ お気に入りリスト", "f_empty": "💛 まだお気に入りがありません。タブ1から保存しよう！",
        "a_title": "➕ 新しいグルメを推薦", "a_desc": "大学周辺のお気に入りをクラスメイトにシェア！",
        "fn": "料理名 / お店の名前", "fc": "カテゴリー", "fd": "食事タグ",
        "fp": "価格 (NTD)", "fw": "徒歩 (分)", "fr": "料理の説明とレビュー",
        "fsub": "🚀 追加する", "fok": "✅ 追加しました！一覧やルーレットで確認してね！"
    },
    "🇻🇳 Tiếng Việt": {
        "title": "🍢 CampusEats: Cẩm Nang Ẩm Thực Đa Ngôn Ngữ",
        "sub": "💛 Khám phá đồ ăn vặt & thức uống ngon quanh Đại học Phùng Giáp! 💛",
        "filt": "🍋 Bộ Lọc Thông Minh", "bud": "💰 Ngân Sách Tối Đa (NTD)", "dist": "🚶 Đi Bộ Tối Đa (phút)",
        "cat": "🍴 Danh Mục", "diet": "🥗 Chế Độ Ăn",
        "diet_opts": ["Tất cả (All)", "Halal / No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Khám Phá", "🎡 2. Vòng Quay", "❤️ 3. Yêu Thích", "➕ 4. Thêm Quán"],
        "show": "✨ Hiển thị {n} địa điểm", "sort": "🔃 Sắp Xếp",
        "sort_opts": ["⭐ Đánh Giá Cao", "💰 Giá Thấp Nhất", "🚶 Gần Nhất"],
        "map": "📍 Google Maps", "save": "❤️ Lưu", "rem": "💔 Xóa",
        "t_save": "❤️ Đã lưu vào Yêu thích! ✨", "t_rem": "💔 Đã xóa!",
        "w_title": "🎡 Vòng Quay May Mắn Chọn Món!",
        "w_desc": "🔊 Bật âm thanh để nghe tiếng quay hồi hộp và nhạc chiến thắng!",
        "w_btn": "🎲 QUAY NGAY!", "w_win": "🎉 Món Ngon May Mắn Hôm Nay:",
        "none": "Không có món nào phù hợp bộ lọc!",
        "f_title": "❤️ Danh Sách Yêu Thích", "f_empty": "💛 Chưa có món yêu thích. Hãy lưu ở Tab 1!",
        "a_title": "➕ Gợi Ý Quán Ăn Mới", "a_desc": "Chia sẻ món ngon quanh trường với cả lớp!",
        "fn": "Tên Món / Quán Ăn", "fc": "Danh Mục", "fd": "Nhãn Chế Độ Ăn",
        "fp": "Giá (NTD)", "fw": "Đi Bộ (phút)", "fr": "Mô tả món ăn & đánh giá",
        "fsub": "🚀 Thêm Món", "fok": "✅ Đã thêm thành công! Kiểm tra Tab 1 hoặc Vòng Quay!"
    },
    "🇹🇭 ภาษาไทย": {
        "title": "🍢 CampusEats: คู่มืออาหารรอบมหาวิทยาลัยหลายภาษา",
        "sub": "💛 ค้นหาสตรีทฟู้ดและเครื่องดื่มสุดอร่อยรอบมหาวิทยาลัยเฟิ่งเจี่ย! 💛",
        "filt": "🍋 ตัวกรองอัจฉริยะ", "bud": "💰 งบสูงสุด (NTD)", "dist": "🚶 เดินสูงสุด (นาที)",
        "cat": "🍴 หมวดหมู่", "diet": "🥗 ประเภทอาหาร",
        "diet_opts": ["ทั้งหมด (All)", "Halal / No Pork", "Vegetarian มังสวิรัติ"],
        "tabs": ["🍽️ 1. สำรวจเมนู", "🎡 2. วงล้อสุ่ม", "❤️ 3. รายการโปรด", "➕ 4. แนะนำร้าน"],
        "show": "✨ แสดง {n} ร้านแนะนำ", "sort": "🔃 เรียงตาม",
        "sort_opts": ["⭐ คะแนนสูงสุด", "💰 ราคาถูกสุด", "🚶 ใกล้ที่สุด"],
        "map": "📍 Google Maps", "save": "❤️ บันทึก", "rem": "💔 ลบ",
        "t_save": "❤️ บันทึกรายการโปรดแล้ว! ✨", "t_rem": "💔 ลบแล้ว!",
        "w_title": "🎡 วงล้อเสี่ยงทายเมนูอาหาร!",
        "w_desc": "🔊 เปิดเสียงเพื่อลุ้นไปกับเสียงติ๊กๆ และเสียงดนตรีฉลอง!",
        "w_btn": "🎲 หมุนวงล้อเลย!", "w_win": "🎉 เมนูนำโชควันนี้:",
        "none": "ไม่มีเมนูที่ตรงกับตัวกรอง!",
        "f_title": "❤️ รายการโปรดของฉัน", "f_empty": "💛 ยังไม่มีรายการโปรด บันทึกได้ที่แท็บ 1!",
        "a_title": "➕ แนะนำร้านอร่อยใหม่", "a_desc": "แชร์ร้านโปรดรอบมหาลัยให้เพื่อนร่วมชั้น!",
        "fn": "ชื่ออาหาร / ชื่อร้าน", "fc": "หมวดหมู่", "fd": "ป้ายกำกับอาหาร",
        "fp": "ราคา (NTD)", "fw": "เดิน (นาที)", "fr": "คำอธิบายอาหารและรีวิว",
        "fsub": "🚀 เพิ่มเมนู", "fok": "✅ เพิ่มเรียบร้อย! ดูได้ที่แท็บ 1 หรือวงล้อ!"
    }
}

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #FFFDF0 0%, #FFF7D6 50%, #E8F8F5 100%); color: #332C1B; }
    section[data-testid="stSidebar"] { background: linear-gradient(180deg, #FFF2B2 0%, #FFE082 100%); border-right: 3px dashed #FFA726; }
    h1 { color: #E65100 !important; text-shadow: 2px 2px 0px #FFE082; }
    h2, h3, h4 { color: #D84315 !important; }
    .food-card { background: #FFFFFF; border: 3px solid #FFD54F; border-radius: 22px; padding: 18px 22px; margin-bottom: 10px; box-shadow: 0 6px 0px #FFE082, 0 8px 16px rgba(255,160,0,0.1); }
    .badge-snack { display:inline-block; background:#FFF3CD; color:#B5651D; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:bold; border:1px solid #FFE082; margin-right:6px; margin-bottom:8px; }
    .badge-drink { display:inline-block; background:#D4EDDA; color:#155724; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:bold; border:1px solid #C3E6CB; margin-right:6px; margin-bottom:8px; }
    .badge-halal { display:inline-block; background:#D1ECF1; color:#0C5460; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:bold; border:1px solid #BEE5EB; margin-right:6px; margin-bottom:8px; }
    .badge-diet { display:inline-block; background:#E8F5E9; color:#2E7D32; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:bold; border:1px solid #C8E6C9; margin-bottom:8px; }
    .stButton > button { background:linear-gradient(90deg, #FF9800, #FFB300); color:white !important; border:2px solid #F57C00; border-radius:999px; padding:6px 18px; font-weight:bold; box-shadow:0 4px 0px #F57C00; }
    button[data-baseweb="tab"] { background:#FFF8E1 !important; border-radius:14px 14px 0 0 !important; padding:10px 16px !important; margin-right:6px !important; border:2px solid #FFD54F !important; }
    button[data-baseweb="tab"] p { color:#E65100 !important; font-weight:bold !important; font-size:0.98rem !important; }
    button[data-baseweb="tab"][aria-selected="true"] { background:#FF9800 !important; border-color:#F57C00 !important; }
    button[data-baseweb="tab"][aria-selected="true"] p { color:#FFFFFF !important; }
</style>
""", unsafe_allow_html=True)

DEFAULT_DATA = [
    {
        "id": 1, "emoji": "🐙", "short": "🐙 Takoyaki", "name": "Osaka Takoyaki 日式章魚燒",
        "cat": "Snacks 夜市小吃", "badge": "badge-snack", "diet": "Halal / No Pork",
        "price": 65, "dist": 3, "rate": 4.8, "query": "逢甲夜市 日式章魚燒",
        "desc": {
            "🇺🇸 English": "Japanese savory octopus balls topped with bonito flakes & mayo — crispy outside, soft inside!",
            "🇹🇼 繁體中文": "日式經典章魚小丸子，淋上美乃滋與柴魚片，外酥內軟超涮嘴！",
            "🇮🇩 Bahasa Indonesia": "Bola-bola gurih isi gurita ala Jepang dengan saus mayo & katsubushi — renyah di luar, lembut di dalam!",
            "🇰🇷 한국어": "가쓰오부시와 마요네즈를 듬뿍 올린 일본식 문어빵 — 겉은 바삭하고 속은 촉촉해요!",
            "🇯🇵 日本語": "かつお節とマヨネーズたっぷりの本場たこ焼き — 外はカリッと中はトロトロ！",
            "🇻🇳 Tiếng Việt": "Bánh bạch tuộc nướng kiểu Nhật phủ cá bào & sốt mayo — ngoài giòn rụm, trong mềm béo!",
            "🇹🇭 ภาษาไทย": "ทาโกะยากิไส้ปลาหมึกยักษ์โรยปลาแห้งและมายองเนส กรอบนอกนุ่มใน!"
        }
    },
    {
        "id": 2, "emoji": "🍹", "short": "🍹 Fruit Juice", "name": "Fresh Fruit Juice 現打果汁",
        "cat": "Drinks 飲料果汁", "badge": "badge-drink", "diet": "Vegetarian",
        "price": 55, "dist": 2, "rate": 4.7, "query": "逢甲夜市 現打果汁",
        "desc": {
            "🇺🇸 English": "Freshly blended seasonal Taiwanese fruits with zero artificial syrup — super refreshing!",
            "🇹🇼 繁體中文": "嚴選台灣當季新鮮水果現點現打，不加人工香精，清爽解膩！",
            "🇮🇩 Bahasa Indonesia": "Jus buah segar musiman Taiwan yang diblender langsung tanpa pemanis buatan — segar banget!",
            "🇰🇷 한국어": "인공 시럽 없이 제철 대만 과일을 바로 갈아 만든 생과일주스 — 정말 상큼해요!",
            "🇯🇵 日本語": "台湾の旬のフルーツをその場で絞ったフレッシュジュース — 甘さ自然で爽快！",
            "🇻🇳 Tiếng Việt": "Nước ép trái cây tươi Đài Loan theo mùa xay tại chỗ, không hương liệu — cực kỳ thanh mát!",
            "🇹🇭 ภาษาไทย": "น้ำผลไม้สดตามฤดูกาลปั่นใหม่แก้วต่อแก้ว ไม่ใส่น้ำเชื่อมสังเคราะห์ สดชื่นสุดๆ!"
        }
    },
    {
        "id": 3, "emoji": "🦀", "short": "🦀 Crabstick", "name": "King Crabstick 炙燒蟹肉棒",
        "cat": "Snacks 夜市小吃", "badge": "badge-snack", "diet": "Halal / No Pork",
        "price": 80, "dist": 4, "rate": 4.9, "query": "逢甲夜市 炙燒蟹肉棒",
        "desc": {
            "🇺🇸 English": "Flame-torched giant crabstick brushed with creamy mentaiko sauce — smoky and juicy!",
            "🇹🇼 繁體中文": "巨無霸蟹肉棒搭配濃郁明太子醬現場炙燒，香氣四溢超滿足！",
            "🇮🇩 Bahasa Indonesia": "Stik kepiting jumbo yang dibakar dengan saus mentaiko creamy — wangi smoky dan juicy!",
            "🇰🇷 한국어": "고소한 명란 마요 소스를 발라 직화로 구운 대왕 게맛살 — 불향 가득!",
            "🇯🇵 日本語": "濃厚な明太子ソースを塗って炙った特大カニカマ — 香ばしくてジューシー！",
            "🇻🇳 Tiếng Việt": "Thanh cua khổng lồ nướng lửa phủ sốt trứng cá tuyết béo ngậy — thơm lừng khó cưỡng!",
            "🇹🇭 ภาษาไทย": "ปูอัดยักษ์เบิร์นไฟราดซอสเมนไทโกะเข้มข้น หอมกลิ่นย่างและฉ่ำมาก!"
        }
    },
    {
        "id": 4, "emoji": "🍗", "short": "🍗 Fried Chicken", "name": "Crispy Fried Chicken 黃金炸雞",
        "cat": "Snacks 夜市小吃", "badge": "badge-snack", "diet": "Halal / No Pork",
        "price": 90, "dist": 4, "rate": 4.8, "query": "逢甲夜市 炸雞",
        "desc": {
            "🇺🇸 English": "Taiwanese night-market style boneless crispy chicken seasoned with pepper salt & basil!",
            "🇹🇼 繁體中文": "台灣夜市必吃無骨黃金炸雞，撒上特製椒鹽與九層塔，酥脆多汁！",
            "🇮🇩 Bahasa Indonesia": "Ayam goreng krispi tanpa tulang khas pasar malam Taiwan dengan bumbu lada garam & daun basil!",
            "🇰🇷 한국어": "후추소금과 바질 향이 어우러진 대만 야시장 스타일 순살 치킨 — 바삭하고 육즙 가득!",
            "🇯🇵 日本語": "台湾夜市の定番！特製スパイスとバジルが香るサクサクジューシーな骨なし唐揚げ！",
            "🇻🇳 Tiếng Việt": "Gà rán giòn không xương kiểu chợ đêm Đài Loan rắc muối tiêu & lá quế — giòn rụm mọng nước!",
            "🇹🇭 ภาษาไทย": "ไก่ทอดกรอบไร้กระดูกสไตล์ตลาดกลางคืนไต้หวัน โรยพริกไทยเกลือและใบโหระพา กรอบฉ่ำ!"
        }
    },
    {
        "id": 5, "emoji": "🧋", "short": "🧋 Bubble Tea", "name": "Bubble Tea Lab 珍珠奶茶",
        "cat": "Drinks 飲料果汁", "badge": "badge-drink", "diet": "Vegetarian",
        "price": 65, "dist": 2, "rate": 4.8, "query": "逢甲大學 珍珠奶茶",
        "desc": {
            "🇺🇸 English": "Classic Taiwanese black milk tea with warm brown-sugar chewy tapioca pearls right by campus!",
            "🇹🇼 繁體中文": "台灣經典黑糖珍珠鮮奶茶，波霸Q彈有嚼勁，校門口步行2分鐘就到！",
            "🇮🇩 Bahasa Indonesia": "Teh susu klasik Taiwan dengan boba gula aren yang kenyal dan manis pas, persis di dekat gerbang kampus!",
            "🇰🇷 한국어": "쫀득한 흑당 타피오카 펄이 들어간 정통 대만 버블티 — 학교 정문 바로 앞!",
            "🇯🇵 日本語": "もちもちの黒糖タピオカがたっぷり入った本場台湾ミルクティー — キャンパス目の前！",
            "🇻🇳 Tiếng Việt": "Trà sữa truyền thống Đài Loan với trân châu đường đen dẻo dai, ngay sát cổng trường!",
            "🇹🇭 ภาษาไทย": "ชานมไข่มุกต้นตำรับไต้หวัน ไข่มุกบราวน์ชูการ์หนึบหนับ อยู่ใกล้ประตูมหาลัยแค่ 2 นาที!"
        }
    },
    {
        "id": 6, "emoji": "🥙", "short": "🥙 Halal Kebab", "name": "Halal Kebab 清真沙威瑪",
        "cat": "Halal 清真料理", "badge": "badge-halal", "diet": "Halal / No Pork",
        "price": 110, "dist": 6, "rate": 4.7, "query": "逢甲 清真 沙威瑪",
        "desc": {
            "🇺🇸 English": "Certified Halal spiced grilled chicken wrap loaded with fresh veggies & garlic sauce — super filling!",
            "🇹🇼 繁體中文": "清真認證香料烤雞肉捲餅，搭配新鮮生菜與特製蒜香醬，份量十足！",
            "🇮🇩 Bahasa Indonesia": "Kebab ayam panggang rempah bersertifikat Halal dengan sayuran segar & saus spesial — mengenyangkan!",
            "🇰🇷 한국어": "할랄 인증 향신료 구운 치킨과 신선한 야채가 가득 들어간 든든한 케밥!",
            "🇯🇵 日本語": "ハラール認証のスパイスグリルチキンと新鮮野菜がぎっしり詰まったボリューム満点ケバブ！",
            "🇻🇳 Tiếng Việt": "Bánh cuộn thịt gà nướng gia vị chuẩn Halal kèm rau tươi & sốt đặc biệt — no căng bụng!",
            "🇹🇭 ภาษาไทย": "เคบับไก่ย่างเครื่องเทศฮาลาลแท้ ใส่ผักสดแน่นๆ และซอสสูตรพิเศษ อิ่มจุใจ!"
        }
    }
]

if "food_data" not in st.session_state: st.session_state.food_data = DEFAULT_DATA.copy()
if "fav" not in st.session_state: st.session_state.fav = load_favs()
if "trigger_hearts" not in st.session_state: st.session_state.trigger_hearts = False

if st.session_state.trigger_hearts:
    components.html("""<script>
    const d=window.parent.document,ic=['❤️','🧡','💛','🥰','✨','💕'];
    for(let i=0;i<35;i++){setTimeout(()=>{const e=d.createElement('div');e.innerText=ic[Math.floor(Math.random()*ic.length)];
    e.style.cssText=`position:fixed;bottom:-40px;left:${Math.random()*85+5}vw;font-size:${Math.random()*26+22}px;z-index:999999;pointer-events:none;transition:transform 1.8s ease-out,opacity 1.8s ease-out;`;
    d.body.appendChild(e);requestAnimationFrame(()=>{e.style.transform=`translateY(-105vh) translateX(${(Math.random()-0.5)*180}px)`;e.style.opacity='0';});
    setTimeout(()=>e.remove(),1900);},i*35);}
    </script>""", height=0)
    st.session_state.trigger_hearts = False

selected_lang = st.sidebar.selectbox("🌐 Language / 語言 / Bahasa", list(LANGS.keys()))
T = LANGS[selected_lang]

st.title(T["title"])
st.markdown(f"**{T['sub']}**")
st.divider()

st.sidebar.header(T["filt"])
budget = st.sidebar.slider(T["bud"], 50, 150, 130, 5)
dist = st.sidebar.slider(T["dist"], 1, 10, 8)
all_cats = ["Snacks 夜市小吃", "Drinks 飲料果汁", "Halal 清真料理"]
cats = st.sidebar.multiselect(T["cat"], all_cats, default=all_cats)
diet_choice = st.sidebar.selectbox(T["diet"], T["diet_opts"])

def match_diet(item_diet, choice):
    if choice == T["diet_opts"][0]: return True
    if "Halal" in choice: return item_diet in ["Halal / No Pork", "Vegetarian"]
    if "Vegetarian" in choice: return item_diet == "Vegetarian"
    return True

items = [x for x in st.session_state.food_data if x["price"] <= budget and x["dist"] <= dist and x["cat"] in cats and match_diet(x["diet"], diet_choice)]

tab1, tab2, tab3, tab4 = st.tabs([T["tabs"][0], T["tabs"][1], f"{T['tabs'][2]} ({len(st.session_state.fav)})", T["tabs"][3]])

with tab1:
    c1, c2 = st.columns([2, 1])
    with c1: st.caption(T["show"].format(n=len(items)))
    with c2: sort_choice = st.selectbox(T["sort"], T["sort_opts"], label_visibility="collapsed")
    if sort_choice == T["sort_opts"][0]: items = sorted(items, key=lambda x: x["rate"], reverse=True)
    elif sort_choice == T["sort_opts"][1]: items = sorted(items, key=lambda x: x["price"])
    else: items = sorted(items, key=lambda x: x["dist"])

    cols = st.columns(2)
    for i, x in enumerate(items):
        with cols[i % 2]:
            food_desc = x["desc"].get(selected_lang, x["desc"]["🇺🇸 English"])
            maps_url = f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(x['query'])}"
            st.markdown(f"""
            <div class="food-card">
                <span class="{x['badge']}">{x['cat']}</span>
                <span class="badge-diet">🌿 {x['diet']}</span>
                <h3>{x['emoji']} {x['name']}</h3>
                <p>⭐ <b>{x['rate']}</b> &nbsp;|&nbsp; 💰 <b>${x['price']} NTD</b> &nbsp;|&nbsp; 🚶 <b>{x['dist']} mins</b></p>
                <p style="color:#5C4D32; font-size:0.93rem;">ℹ️ {food_desc}</p>
            </div>
            """, unsafe_allow_html=True)
            b1, b2 = st.columns(2)
            with b1:
                is_fav = x["id"] in st.session_state.fav
                if st.button(T["rem"] if is_fav else T["save"], key=f"f{x['id']}"):
                    if is_fav: st.session_state.fav.remove(x["id"]); st.toast(T["t_rem"])
                    else: st.session_state.fav.append(x["id"]); st.session_state.trigger_hearts = True; st.toast(T["t_save"])
                    save_favs(st.session_state.fav); st.rerun()
            with b2: st.link_button(T["map"], maps_url)

with tab2:
    st.subheader(T["w_title"])
    st.write(T["w_desc"])
    if not items: st.warning(T["none"])
    else:
        w_json = json.dumps([{"short": x["short"], "emoji": x["emoji"], "name": x["name"], "price": x["price"], "dist": x["dist"]} for x in items])
        components.html(f"""
        <div style="display:flex;flex-direction:column;align-items:center;font-family:sans-serif;padding:10px;">
            <div style="position:relative;width:350px;height:350px;">
                <div style="position:absolute;top:-16px;left:50%;transform:translateX(-50%);z-index:10;width:0;height:0;border-left:18px solid transparent;border-right:18px solid transparent;border-top:34px solid #E65100;"></div>
                <canvas id="wc" width="350" height="350" style="border-radius:50%;box-shadow:0 10px 25px rgba(230,81,0,0.25);border:6px solid #FF9800;background:white;"></canvas>
            </div>
            <button id="sb" onclick="spin()" style="margin-top:18px;background:linear-gradient(90deg,#FF9800,#FFB300);color:white;border:3px solid #E65100;border-radius:999px;padding:12px 32px;font-size:18px;font-weight:bold;cursor:pointer;box-shadow:0 5px 0px #E65100;">{T['w_btn']}</button>
            <div id="rb" style="margin-top:16px;padding:14px 22px;border-radius:18px;background:#FFF8E1;border:3px solid #FFD54F;color:#D84315;font-size:17px;font-weight:bold;text-align:center;display:none;"></div>
        </div>
        <script>
            const items={w_json},cols=['#FFD54F','#A5D6A7','#80DEEA','#FFCC80','#FFF59D','#B2DFDB'],c=document.getElementById('wc'),ctx=c.getContext('2d'),n=items.length,arc=(2*Math.PI)/n;
            let ang=0,sp=false,ls=-1,ac=null;
            function tick(){{if(!ac)ac=new(window.AudioContext||window.webkitAudioContext)();const o=ac.createOscillator(),g=ac.createGain();o.type='triangle';o.frequency.setValueAtTime(650,ac.currentTime);o.frequency.exponentialRampToValueAtTime(220,ac.currentTime+0.045);g.gain.setValueAtTime(0.25,ac.currentTime);g.gain.exponentialRampToValueAtTime(0.001,ac.currentTime+0.045);o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+0.05);}}
            function win(){{if(!ac)ac=new(window.AudioContext||window.webkitAudioContext)();[523.25,659.25,783.99,1046.5].forEach((f,i)=>{{const o=ac.createOscillator(),g=ac.createGain();o.type='sine';o.frequency.setValueAtTime(f,ac.currentTime+i*0.11);g.gain.setValueAtTime(0.28,ac.currentTime+i*0.11);g.gain.exponentialRampToValueAtTime(0.001,ac.currentTime+i*0.11+0.35);o.connect(g);g.connect(ac.destination);o.start(ac.currentTime+i*0.11);o.stop(ac.currentTime+i*0.11+0.36);}});}}
            function draw(){{ctx.clearRect(0,0,350,350);for(let i=0;i<n;i++){{const a=ang+i*arc;ctx.beginPath();ctx.fillStyle=cols[i%cols.length];ctx.moveTo(175,175);ctx.arc(175,175,169,a,a+arc);ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#FFF';ctx.stroke();ctx.save();ctx.translate(175,175);ctx.rotate(a+arc/2);ctx.textAlign='right';ctx.fillStyle='#3E2723';ctx.font='bold 14px sans-serif';ctx.fillText(items[i].short,150,5);ctx.restore();}}ctx.beginPath();ctx.arc(175,175,25,0,2*Math.PI);ctx.fillStyle='#FF9800';ctx.fill();ctx.lineWidth=4;ctx.strokeStyle='#FFF';ctx.stroke();}}
            function spin(){{if(sp)return;if(!ac)ac=new(window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume();sp=true;document.getElementById('sb').disabled=true;document.getElementById('rb').style.display='none';const dur=4200,rot=Math.PI*2*(6+Math.random()*4),sa=ang,st=performance.now();function anim(now){{const p=Math.min((now-st)/dur,1),e=1-Math.pow(1-p,3);ang=sa+rot*e;draw();const na=(1.5*Math.PI-(ang%(2*Math.PI))+2*Math.PI)%(2*Math.PI),cs=Math.floor(na/arc)%n;if(cs!==ls){{tick();ls=cs;}}if(p<1)requestAnimationFrame(anim);else{{sp=false;document.getElementById('sb').disabled=false;win();const w=items[cs],rb=document.getElementById('rb');rb.style.display='block';rb.innerHTML=`{T['w_win']}<br><span style="font-size:21px;color:#E65100;">${{w.emoji}} ${{w.name}}</span><br>💰 $${{w.price}} NTD | 🚶 ${{w.dist}} mins`;}}}}requestAnimationFrame(anim);}}
            draw();
        </script>""", height=520)

with tab3:
    st.subheader(T["f_title"])
    favs = [x for x in st.session_state.food_data if x["id"] in st.session_state.fav]
    if not favs: st.info(T["f_empty"])
    for x in favs:
        st.markdown(f"""
        <div class="food-card">
            <h4>❤️ {x['emoji']} {x['name']}</h4>
            <p><span class="{x['badge']}">{x['cat']}</span> <span class="badge-diet">🌿 {x['diet']}</span> &nbsp; 💰 <b>${x['price']} NTD</b> &nbsp;|&nbsp; 🚶 <b>{x['dist']} mins</b> &nbsp;|&nbsp; ⭐ <b>{x['rate']}</b></p>
        </div>
        """, unsafe_allow_html=True)

with tab4:
    st.subheader(T["a_title"])
    st.write(T["a_desc"])
    with st.form("add_form", clear_on_submit=True):
        nn = st.text_input(T["fn"], placeholder="e.g., Sweet Potato Balls 地瓜球")
        c1, c2 = st.columns(2)
        with c1:
            nc = st.selectbox(T["fc"], all_cats)
            np = st.number_input(T["fp"], 20, 300, 60, 5)
        with c2:
            nd = st.selectbox(T["fd"], ["Halal / No Pork", "Vegetarian", "Regular"])
            nw = st.number_input(T["fw"], 1, 20, 3)
        nr = st.text_input(T["fr"], placeholder="Crispy fried sweet potato balls! 超Q彈地瓜球！")
        if st.form_submit_button(T["fsub"]) and nn.strip():
            bmap = {"Snacks 夜市小吃": "badge-snack", "Drinks 飲料果汁": "badge-drink", "Halal 清真料理": "badge-halal"}
            txt = nr.strip() or "Recommended by classmate! 同學推薦美食！"
            st.session_state.food_data.append({
                "id": max(x["id"] for x in st.session_state.food_data) + 1,
                "emoji": "🍽️", "short": f"🍽️ {nn[:12]}", "name": nn.strip(),
                "cat": nc, "badge": bmap.get(nc, "badge-snack"), "diet": nd,
                "price": int(np), "dist": int(nw), "rate": 4.9,
                "query": f"逢甲夜市 {nn.strip()}",
                "desc": {k: txt for k in LANGS}
            })
            st.success(T["fok"])
