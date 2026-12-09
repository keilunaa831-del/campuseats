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
        "title": "🍢 CampusEats: Multilingual Campus Food & Drink Guide",
        "sub": "💛 Discover street food, bubble tea, cafés & restaurants near Feng Chia University! 💛",
        "filt": "🍋 Smart Filters", "bud": "💰 Price Range (NTD)",
        "bud_opts": ["All Prices", "Under $100", "$100 – $200", "$200 – $500", "Over $500 ($500+)", "✏️ Custom Min–Max"],
        "min_p": "Min (NTD)", "max_p": "Max (NTD)",
        "tier": "🏪 Dining Level",
        "tier_opts": ["🏪 Convenience Store 便利商店", "🍢 Street Food & Drinks 夜市小吃飲品", "🍽️ Restaurant & Café 餐廳咖啡廳"],
        "dist": "🚶 Max Walk (mins)", "diet": "🥗 Dietary Filter",
        "diet_opts": ["All", "Halal / No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Discover", "🎡 2. Spin the Wheel", "❤️ 3. Favorites", "➕ 4. Add Spot"],
        "show": "✨ Showing {n} spots", "sort": "🔃 Sort",
        "sort_opts": ["⭐ Highest Rated", "💰 Lowest Price", "🚶 Closest"],
        "map": "📍 Google Maps", "save": "❤️ Save", "rem": "💔 Remove",
        "t_save": "❤️ Saved to Favorites! ✨", "t_rem": "💔 Removed!",
        "w_title": "🎡 Spin the Wheel! Random Food & Drink Picker",
        "w_desc": "🔊 Turn on volume for suspenseful ticking & winning fanfare!",
        "w_btn": "🎲 SPIN NOW!", "w_win": "🎉 Today's Lucky Pick:",
        "none": "No spots match your current filters!",
        "f_title": "❤️ My Saved Favorites", "f_empty": "💛 No favorites yet. Save some from Tab 1!",
        "a_title": "➕ Recommend a Campus Spot", "a_desc": "Share your favorite food or drink near campus!",
        "fn": "Food / Drink / Venue Name", "fc": "Dining Level", "fd": "Dietary Tag",
        "fp": "Price (NTD)", "fw": "Walk (mins)", "fr": "What is this item & review?",
        "fsub": "🚀 Add Spot", "fok": "✅ Added! Check Tab 1 or the Wheel!"
    },
    "🇹🇼 繁體中文": {
        "title": "🍢 CampusEats：校園多語言美食飲品推薦系統",
        "sub": "💛 涵蓋便利商店、夜市小吃手搖飲與餐廳咖啡廳的逢甲美食指南！ 💛",
        "filt": "🍋 智慧篩選", "bud": "💰 價格範圍 (NTD)",
        "bud_opts": ["全部價格 (All)", "100元以下 (<$100)", "100 – 200元", "200 – 500元", "500元以上 ($500+)", "✏️ 自訂價格區間"],
        "min_p": "最低 (NTD)", "max_p": "最高 (NTD)",
        "tier": "🏪 餐廳等級",
        "tier_opts": ["🏪 Convenience Store 便利商店", "🍢 Street Food & Drinks 夜市小吃飲品", "🍽️ Restaurant & Café 餐廳咖啡廳"],
        "dist": "🚶 最遠步行 (分鐘)", "diet": "🥗 飲食偏好",
        "diet_opts": ["全部 (All)", "Halal / No Pork 清真無豬肉", "Vegetarian 素食"],
        "tabs": ["🍽️ 1. 探索美食", "🎡 2. 美食轉盤", "❤️ 3. 我的最愛", "➕ 4. 推薦美食"],
        "show": "✨ 共顯示 {n} 間推薦美食飲品", "sort": "🔃 排序",
        "sort_opts": ["⭐ 最高評分", "💰 最低價格", "🚶 最近距離"],
        "map": "📍 Google 地圖", "save": "❤️ 收藏", "rem": "💔 取消",
        "t_save": "❤️ 已加入我的最愛！ ✨", "t_rem": "💔 已取消收藏！",
        "w_title": "🎡 幸運美食飲品大轉盤！",
        "w_desc": "🔊 開啟音量享受緊張刺激的轉盤音效與中獎音樂！",
        "w_btn": "🎲 開始轉盤！", "w_win": "🎉 今日幸運推薦：",
        "none": "目前篩選條件下沒有符合的項目！",
        "f_title": "❤️ 我的最愛清單", "f_empty": "💛 尚未收藏任何項目，快去第一頁收藏吧！",
        "a_title": "➕ 推薦校園周邊新美食或飲品", "a_desc": "把你的逢甲口袋名單分享給全班同學！",
        "fn": "美食 / 飲品 / 店家名稱", "fc": "餐廳等級", "fd": "飲食標籤",
        "fp": "價格 (NTD)", "fw": "步行 (分鐘)", "fr": "食物飲品介紹與評價",
        "fsub": "🚀 新增推薦", "fok": "✅ 新增成功！快去探索美食或轉盤看看！"
    },
    "🇮🇩 Bahasa Indonesia": {
        "title": "🍢 CampusEats: Panduan Kuliner & Minuman Kampus",
        "sub": "💛 Pilihan jajanan, boba, kafe & restoran di sekitar Universitas Feng Chia! 💛",
        "filt": "🍋 Filter Pintar", "bud": "💰 Rentang Harga (NTD)",
        "bud_opts": ["Semua Harga", "Di bawah $100", "$100 – $200", "$200 – $500", "Di atas $500 ($500+)", "✏️ Ketik Harga Sendiri"],
        "min_p": "Min (NTD)", "max_p": "Maks (NTD)",
        "tier": "🏪 Tingkatan Tempat",
        "tier_opts": ["🏪 Convenience Store 便利商店", "🍢 Street Food & Drinks 夜市小吃飲品", "🍽️ Restaurant & Café 餐廳咖啡廳"],
        "dist": "🚶 Jalan Kaki Maks (menit)", "diet": "🥗 Filter Diet",
        "diet_opts": ["Semua (All)", "Halal / No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Jelajahi", "🎡 2. Putar Roda", "❤️ 3. Favorit", "➕ 4. Tambah Menu"],
        "show": "✨ Menampilkan {n} tempat", "sort": "🔃 Urutkan",
        "sort_opts": ["⭐ Rating Tertinggi", "💰 Harga Termurah", "🚶 Terdekat"],
        "map": "📍 Google Maps", "save": "❤️ Simpan", "rem": "💔 Hapus",
        "t_save": "❤️ Tersimpan di Favorit! ✨", "t_rem": "💔 Dihapus dari Favorit!",
        "w_title": "🎡 Spin the Wheel! Roda Keberuntungan",
        "w_desc": "🔊 Nyalakan volume untuk efek suara detak & fanfare kemenangan!",
        "w_btn": "🎲 PUTAR RODA!", "w_win": "🎉 Pilihan Beruntung Hari Ini:",
        "none": "Tidak ada menu yang cocok dengan filter!",
        "f_title": "❤️ Daftar Favorit Saya", "f_empty": "💛 Belum ada favorit. Simpan dulu di Tab 1!",
        "a_title": "➕ Rekomendasikan Kuliner / Minuman Baru", "a_desc": "Bagikan makanan atau minuman favoritmu ke teman sekelas!",
        "fn": "Nama Makanan / Minuman", "fc": "Tingkatan Tempat", "fd": "Label Diet",
        "fp": "Harga (NTD)", "fw": "Jalan Kaki (menit)", "fr": "Deskripsi & ulasan singkat",
        "fsub": "🚀 Tambah Menu", "fok": "✅ Berhasil ditambahkan! Cek Tab 1 atau Roda Putar!"
    },
    "🇰🇷 한국어": {
        "title": "🍢 CampusEats: 다국어 캠퍼스 맛집 & 음료 가이드",
        "sub": "💛 펑자대학교 근처 편의점, 야시장 간식, 버블티, 카페, 레스토랑까지 한눈에! 💛",
        "filt": "🍋 스마트 필터", "bud": "💰 가격 범위 (NTD)",
        "bud_opts": ["전체 가격", "$100 미만", "$100 – $200", "$200 – $500", "$500 이상 ($500+)", "✏️ 직접 가격 입력"],
        "min_p": "최소 (NTD)", "max_p": "최대 (NTD)",
        "tier": "🏪 식당 등급",
        "tier_opts": ["🏪 Convenience Store 便利商店", "🍢 Street Food & Drinks 夜市小吃飲品", "🍽️ Restaurant & Café 餐廳咖啡廳"],
        "dist": "🚶 최대 도보 (분)", "diet": "🥗 식단 필터",
        "diet_opts": ["전체 (All)", "Halal / No Pork 할랄·무돈육", "Vegetarian 채식"],
        "tabs": ["🍽️ 1. 맛집 탐색", "🎡 2. 룰렛 돌리기", "❤️ 3. 즐겨찾기", "➕ 4. 메뉴 추가"],
        "show": "✨ 총 {n}개의 추천 표시 중", "sort": "🔃 정렬",
        "sort_opts": ["⭐ 평점 높은순", "💰 가격 낮은순", "🚶 거리 가까운순"],
        "map": "📍 Google 지도", "save": "❤️ 저장", "rem": "💔 삭제",
        "t_save": "❤️ 즐겨찾기에 저장됨! ✨", "t_rem": "💔 삭제되었습니다!",
        "w_title": "🎡 행운의 음식·음료 룰렛!",
        "w_desc": "🔊 긴장감 넘치는 룰렛 효과음과 팡파르를 위해 소리를 켜세요!",
        "w_btn": "🎲 룰렛 돌리기!", "w_win": "🎉 오늘의 행운 추천:",
        "none": "필터 조건에 맞는 메뉴가 없습니다!",
        "f_title": "❤️ 저장한 즐겨찾기 목록", "f_empty": "💛 저장된 항목이 없습니다. 첫 번째 탭에서 저장하세요!",
        "a_title": "➕ 새로운 캠퍼스 맛집·음료 추천", "a_desc": "학교 근처 맛집이나 카페를 친구들과 공유해 보세요!",
        "fn": "음식 / 음료 / 가게 이름", "fc": "식당 등급", "fd": "식단 태그",
        "fp": "가격 (NTD)", "fw": "도보 (분)", "fr": "메뉴 설명 및 리뷰",
        "fsub": "🚀 추가하기", "fok": "✅ 추가 완료! 탐색 탭이나 룰렛에서 확인하세요!"
    },
    "🇯🇵 日本語": {
        "title": "🍢 CampusEats：多言語キャンパスグルメ＆ドリンクガイド",
        "sub": "💛 逢甲大学周辺の屋台グルメ・タピオカ・カフェ・レストランをまとめて検索！ 💛",
        "filt": "🍋 スマートフィルター", "bud": "💰 価格帯 (NTD)",
        "bud_opts": ["すべての価格", "$100 未満", "$100 – $200", "$200 – $500", "$500 以上 ($500+)", "✏️ 価格を直接入力"],
        "min_p": "下限 (NTD)", "max_p": "上限 (NTD)",
        "tier": "🏪 お店のタイプ",
        "tier_opts": ["🏪 Convenience Store 便利商店", "🍢 Street Food & Drinks 夜市小吃飲品", "🍽️ Restaurant & Café 餐廳咖啡廳"],
        "dist": "🚶 最大徒歩 (分)", "diet": "🥗 食事フィルター",
        "diet_opts": ["すべて (All)", "Halal / No Pork ハラール・豚肉なし", "Vegetarian ベジタリアン"],
        "tabs": ["🍽️ 1. グルメを探す", "🎡 2. ルーレット", "❤️ 3. お気に入り", "➕ 4. お店を追加"],
        "show": "✨ {n} 件のおすすめを表示中", "sort": "🔃 並び替え",
        "sort_opts": ["⭐ 評価が高い順", "💰 価格が安い順", "🚶 距離が近い順"],
        "map": "📍 Googleマップ", "save": "❤️ 保存", "rem": "💔 解除",
        "t_save": "❤️ お気に入りに保存しました！ ✨", "t_rem": "💔 解除しました！",
        "w_title": "🎡 グルメ＆ドリンク回転ルーレット！",
        "w_desc": "🔊 ドキドキの回転音とファンファーレを楽しむため音量をオンにしてね！",
        "w_btn": "🎲 ルーレットを回す！", "w_win": "🎉 今日のラッキーメニュー：",
        "none": "条件に一致するお店がありません！",
        "f_title": "❤️ お気に入りリスト", "f_empty": "💛 まだお気に入りがありません。タブ1から保存しよう！",
        "a_title": "➕ 新しいグルメ・ドリンクを推薦", "a_desc": "大学周辺のお気に入りをクラスメイトにシェア！",
        "fn": "料理・ドリンク / お店の名前", "fc": "お店のタイプ", "fd": "食事タグ",
        "fp": "価格 (NTD)", "fw": "徒歩 (分)", "fr": "説明とレビュー",
        "fsub": "🚀 追加する", "fok": "✅ 追加しました！一覧やルーレットで確認してね！"
    },
    "🇻🇳 Tiếng Việt": {
        "title": "🍢 CampusEats: Cẩm Nang Ẩm Thực & Đồ Uống Đa Ngôn Ngữ",
        "sub": "💛 Từ trà sữa, ăn vặt chợ đêm đến quán cà phê & nhà hàng quanh ĐH Phùng Giáp! 💛",
        "filt": "🍋 Bộ Lọc Thông Minh", "bud": "💰 Khoảng Giá (NTD)",
        "bud_opts": ["Tất cả mức giá", "Dưới $100", "$100 – $200", "$200 – $500", "Trên $500 ($500+)", "✏️ Tự Nhập Giá"],
        "min_p": "Tối thiểu (NTD)", "max_p": "Tối đa (NTD)",
        "tier": "🏪 Cấp Độ Quán",
        "tier_opts": ["🏪 Convenience Store 便利商店", "🍢 Street Food & Drinks 夜市小吃飲品", "🍽️ Restaurant & Café 餐廳咖啡廳"],
        "dist": "🚶 Đi Bộ Tối Đa (phút)", "diet": "🥗 Chế Độ Ăn",
        "diet_opts": ["Tất cả (All)", "Halal / No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Khám Phá", "🎡 2. Vòng Quay", "❤️ 3. Yêu Thích", "➕ 4. Thêm Quán"],
        "show": "✨ Hiển thị {n} địa điểm", "sort": "🔃 Sắp Xếp",
        "sort_opts": ["⭐ Đánh Giá Cao", "💰 Giá Thấp Nhất", "🚶 Gần Nhất"],
        "map": "📍 Google Maps", "save": "❤️ Lưu", "rem": "💔 Xóa",
        "t_save": "❤️ Đã lưu vào Yêu thích! ✨", "t_rem": "💔 Đã xóa!",
        "w_title": "🎡 Vòng Quay May Mắn Chọn Món & Đồ Uống!",
        "w_desc": "🔊 Bật âm thanh để nghe tiếng quay hồi hộp và nhạc chiến thắng!",
        "w_btn": "🎲 QUAY NGAY!", "w_win": "🎉 Lựa Chọn May Mắn Hôm Nay:",
        "none": "Không có món nào phù hợp bộ lọc!",
        "f_title": "❤️ Danh Sách Yêu Thích", "f_empty": "💛 Chưa có món yêu thích. Hãy lưu ở Tab 1!",
        "a_title": "➕ Gợi Ý Quán Ăn / Đồ Uống Mới", "a_desc": "Chia sẻ món ngon quanh trường với cả lớp!",
        "fn": "Tên Món / Đồ Uống / Quán", "fc": "Cấp Độ Quán", "fd": "Nhãn Chế Độ Ăn",
        "fp": "Giá (NTD)", "fw": "Đi Bộ (phút)", "fr": "Mô tả & đánh giá ngắn",
        "fsub": "🚀 Thêm Món", "fok": "✅ Đã thêm thành công! Kiểm tra Tab 1 hoặc Vòng Quay!"
    },
    "🇹🇭 ภาษาไทย": {
        "title": "🍢 CampusEats: คู่มืออาหารและเครื่องดื่มรอบมหาวิทยาลัย",
        "sub": "💛 ครบทั้งชานมไข่มุก สตรีทฟู้ด คาเฟ่ และร้านอาหารรอบมหาวิทยาลัยเฟิ่งเจี่ย! 💛",
        "filt": "🍋 ตัวกรองอัจฉริยะ", "bud": "💰 ช่วงราคา (NTD)",
        "bud_opts": ["ทุกราคา", "ต่ำกว่า $100", "$100 – $200", "$200 – $500", "มากกว่า $500 ($500+)", "✏️ กรอกราคาเอง"],
        "min_p": "ต่ำสุด (NTD)", "max_p": "สูงสุด (NTD)",
        "tier": "🏪 ระดับร้านอาหาร",
        "tier_opts": ["🏪 Convenience Store 便利商店", "🍢 Street Food & Drinks 夜市小吃飲品", "🍽️ Restaurant & Café 餐廳咖啡廳"],
        "dist": "🚶 เดินสูงสุด (นาที)", "diet": "🥗 ประเภทอาหาร",
        "diet_opts": ["ทั้งหมด (All)", "Halal / No Pork", "Vegetarian มังสวิรัติ"],
        "tabs": ["🍽️ 1. สำรวจเมนู", "🎡 2. วงล้อสุ่ม", "❤️ 3. รายการโปรด", "➕ 4. แนะนำร้าน"],
        "show": "✨ แสดง {n} ร้านแนะนำ", "sort": "🔃 เรียงตาม",
        "sort_opts": ["⭐ คะแนนสูงสุด", "💰 ราคาถูกสุด", "🚶 ใกล้ที่สุด"],
        "map": "📍 Google Maps", "save": "❤️ บันทึก", "rem": "💔 ลบ",
        "t_save": "❤️ บันทึกรายการโปรดแล้ว! ✨", "t_rem": "💔 ลบแล้ว!",
        "w_title": "🎡 วงล้อเสี่ยงทายอาหารและเครื่องดื่ม!",
        "w_desc": "🔊 เปิดเสียงเพื่อลุ้นไปกับเสียงติ๊กๆ และเสียงดนตรีฉลอง!",
        "w_btn": "🎲 หมุนวงล้อเลย!", "w_win": "🎉 เมนูนำโชควันนี้:",
        "none": "ไม่มีเมนูที่ตรงกับตัวกรอง!",
        "f_title": "❤️ รายการโปรดของฉัน", "f_empty": "💛 ยังไม่มีรายการโปรด บันทึกได้ที่แท็บ 1!",
        "a_title": "➕ แนะนำร้านอาหารหรือเครื่องดื่มใหม่", "a_desc": "แชร์ร้านโปรดรอบมหาลัยให้เพื่อนร่วมชั้น!",
        "fn": "ชื่ออาหาร / เครื่องดื่ม / ร้าน", "fc": "ระดับร้านอาหาร", "fd": "ป้ายกำกับอาหาร",
        "fp": "ราคา (NTD)", "fw": "เดิน (นาที)", "fr": "คำอธิบายและรีวิวสั้นๆ",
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
    .badge-cvs { display:inline-block; background:#E0F2F1; color:#00695C; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:bold; border:1px solid #80CBC4; margin-right:6px; margin-bottom:8px; }
    .badge-street { display:inline-block; background:#FFF3CD; color:#B5651D; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:bold; border:1px solid #FFE082; margin-right:6px; margin-bottom:8px; }
    .badge-rest { display:inline-block; background:#FFE0B2; color:#E65100; padding:4px 12px; border-radius:999px; font-size:0.82rem; font-weight:bold; border:1px solid #FFCC80; margin-right:6px; margin-bottom:8px; }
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
        "id": 1, "emoji": "🍙", "short": "🍙 7-11 Bento", "name": "7-ELEVEN Fresh Bento & Onigiri 便利商店鮮食",
        "tier": "🏪 Convenience Store 便利商店", "badge": "badge-cvs", "diet": "Halal / No Pork",
        "price": 85, "dist": 1, "rate": 4.6, "query": "逢甲大學 7-ELEVEN",
        "desc": {
            "🇺🇸 English": "24/7 quick & budget-friendly microwave bento and tuna onigiri right outside the campus gate!",
            "🇹🇼 繁體中文": "24小時隨時可買的平價微波便當與鮪魚御飯糰，校門口轉角就到！",
            "🇮🇩 Bahasa Indonesia": "Bento praktis 24 jam dan onigiri tuna hemat langsung di depan gerbang kampus!",
            "🇰🇷 한국어": "캠퍼스 바로 앞에서 24시간 간편하게 즐기는 가성비 도시락 & 참치 삼각김밥!",
            "🇯🇵 日本語": "キャンパス目の前で24時間手軽に買えるコスパ抜群のお弁当・ツナおにぎり！",
            "🇻🇳 Tiếng Việt": "Cơm hộp tiện lợi 24/7 và cơm nắm cá ngừ giá rẻ ngay cổng trường!",
            "🇹🇭 ภาษาไทย": "ข้าวกล่องอุ่นร้อนและโอนิกิริทูน่าราคาประหยัด เปิด 24 ชม. หน้ามหาลัย!"
        }
    },
    {
        "id": 2, "emoji": "🧋", "short": "🧋 Boba Milk Tea", "name": "Brown Sugar Boba Milk Tea 黑糖珍珠鮮奶",
        "tier": "🍢 Street Food & Drinks 夜市小吃飲品", "badge": "badge-street", "diet": "Vegetarian",
        "price": 65, "dist": 2, "rate": 4.9, "query": "逢甲夜市 黑糖珍珠鮮奶",
        "desc": {
            "🇺🇸 English": "Iconic Taiwanese hand-shaken drink with warm caramelized brown-sugar pearls and fresh milk!",
            "🇹🇼 繁體中文": "逢甲必喝經典手搖飲！現炒黑糖波霸搭配香濃鮮奶，Q彈不甜膩！",
            "🇮🇩 Bahasa Indonesia": "Minuman khas Taiwan dengan boba gula aren hangat yang kenyal dan susu segar creamy!",
            "🇰🇷 한국어": "따뜻한 흑당 타피오카 펄과 신선한 우유가 어우러진 대만 대표 버블티!",
            "🇯🇵 日本語": "もちもちの温かい黒糖タピオカと濃厚ミルクが絶品の台湾定番ドリンク！",
            "🇻🇳 Tiếng Việt": "Trà sữa tươi trân châu đường đen nấu ấm dẻo thơm — thức uống nhất định phải thử ở Phùng Giáp!",
            "🇹🇭 ภาษาไทย": "ชานมไข่มุกบราวน์ชูการ์คั่วสด ไข่มุกอุ่นหนึบหนับกับนมสดแท้ เมนูดังย่านเฟิ่งเจี่ย!"
        }
    },
    {
        "id": 3, "emoji": "🍹", "short": "🍹 Fruit Tea", "name": "Passionfruit Boba Green Tea 百香雙響炮",
        "tier": "🍢 Street Food & Drinks 夜市小吃飲品", "badge": "badge-street", "diet": "Vegetarian",
        "price": 60, "dist": 3, "rate": 4.8, "query": "逢甲 飲料店 百香雙響炮",
        "desc": {
            "🇺🇸 English": "Refreshing iced jasmine green tea loaded with tangy Taiwanese passionfruit, boba & coconut jelly!",
            "🇹🇼 繁體中文": "酸甜百香果綠茶加上珍珠與椰果雙重口感，夏天消暑解渴第一名！",
            "🇮🇩 Bahasa Indonesia": "Es teh hijau melati dengan markisa segar, boba, dan nata de coco — asam manis menyegarkan!",
            "🇰🇷 한국어": "상큼한 패션후르츠 녹차에 타피오카 펄과 나타드코코가 가득 들어간 시원한 음료!",
            "🇯🇵 日本語": "爽やかなパッションフルーツ緑茶にタピオカとナタデココが入った人気ドリンク！",
            "🇻🇳 Tiếng Việt": "Trà xanh chanh dây chua ngọt kết hợp trân châu và thạch dừa giòn sần sật cực giải nhiệt!",
            "🇹🇭 ภาษาไทย": "ชาเขียวมะลิเสาวรสเปรี้ยวหวาน ใส่ทั้งไข่มุกและวุ้นมะพร้าว เคี้ยวเพลินสดชื่นสุดๆ!"
        }
    },
    {
        "id": 4, "emoji": "🐙", "short": "🐙 Takoyaki", "name": "Osaka Takoyaki 日式章魚燒",
        "tier": "🍢 Street Food & Drinks 夜市小吃飲品", "badge": "badge-street", "diet": "Halal / No Pork",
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
        "id": 5, "emoji": "🥙", "short": "🥙 Halal Kebab", "name": "Halal Chicken Kebab 清真沙威瑪",
        "tier": "🍢 Street Food & Drinks 夜市小吃飲品", "badge": "badge-street", "diet": "Halal / No Pork",
        "price": 120, "dist": 5, "rate": 4.8, "query": "逢甲 清真 沙威瑪",
        "desc": {
            "🇺🇸 English": "Certified Halal spiced grilled chicken wrap loaded with fresh veggies & garlic sauce!",
            "🇹🇼 繁體中文": "清真認證香料烤雞肉捲餅，搭配新鮮生菜與特製蒜香醬，份量十足！",
            "🇮🇩 Bahasa Indonesia": "Kebab ayam panggang rempah bersertifikat Halal dengan sayuran segar & saus spesial!",
            "🇰🇷 한국어": "할랄 인증 향신료 구운 치킨과 신선한 야채가 가득 들어간 든든한 케밥!",
            "🇯🇵 日本語": "ハラール認証のスパイスグリルチキンと新鮮野菜がぎっしり詰まったケバブ！",
            "🇻🇳 Tiếng Việt": "Bánh cuộn thịt gà nướng gia vị chuẩn Halal kèm rau tươi & sốt đặc biệt!",
            "🇹🇭 ภาษาไทย": "เคบับไก่ย่างเครื่องเทศฮาลาลแท้ ใส่ผักสดแน่นๆ และซอสสูตรพิเศษ!"
        }
    },
    {
        "id": 6, "emoji": "🍵", "short": "🍵 Matcha Café", "name": "Uji Matcha Latte & Tart Café 宇治抹茶咖啡廳",
        "tier": "🍽️ Restaurant & Café 餐廳咖啡廳", "badge": "badge-rest", "diet": "Vegetarian",
        "price": 220, "dist": 5, "rate": 4.8, "query": "逢甲 抹茶 咖啡廳",
        "desc": {
            "🇺🇸 English": "Cozy study café ($200–$500 tier) serving ceremonial Japanese matcha latte & handmade desserts!",
            "🇹🇼 繁體中文": "適合讀書聊天的質感咖啡廳（200–500元價位），提供濃厚宇治抹茶拿鐵與手作甜點！",
            "🇮🇩 Bahasa Indonesia": "Kafe nyaman untuk nugas (kelas $200–$500) dengan Uji matcha latte autentik & dessert homemade!",
            "🇰🇷 한국어": "공부하기 좋은 아늑한 카페 ($200–$500대) — 진한 우지 말차 라떼와 수제 디저트 전문!",
            "🇯🇵 日本語": "勉強にもぴったりの落ち着いたカフェ（$200〜$500価格帯・本格宇治抹茶ラテ＆スイーツ）！",
            "🇻🇳 Tiếng Việt": "Quán cà phê ấm cúng để học bài (tầm giá $200–$500) phục vụ matcha latte Nhật & bánh ngọt!",
            "🇹🇭 ภาษาไทย": "คาเฟ่บรรยากาศดีเหมาะนั่งอ่านหนังสือ (ช่วงราคา $200–$500) เสิร์ฟอุจิมัทฉะลาเต้และขนมโฮมเมด!"
        }
    },
    {
        "id": 7, "emoji": "🍲", "short": "🍲 Hotpot", "name": "Feng Chia Stone Hotpot 逢甲石頭小火鍋",
        "tier": "🍽️ Restaurant & Café 餐廳咖啡廳", "badge": "badge-rest", "diet": "Halal / No Pork",
        "price": 280, "dist": 6, "rate": 4.8, "query": "逢甲 石頭火鍋",
        "desc": {
            "🇺🇸 English": "Sit-down individual hotpot restaurant ($200–$500 tier) with beef/seafood broth & free-flow drinks!",
            "🇹🇼 繁體中文": "舒適內用個人石頭小火鍋（200–500元價位），可選牛肉或海鮮鍋，附飲料無限暢飲！",
            "🇮🇩 Bahasa Indonesia": "Restoran hotpot personal nyaman (kelas $200–$500) pilihan daging sapi/seafood + free minuman!",
            "🇰🇷 한국어": "소고기·해산물 육수를 선택할 수 있는 1인 훠궈 레스토랑 ($200–$500대, 음료 무제한)!",
            "🇯🇵 日本語": "牛肉や海鮮スープが選べる一人鍋レストラン（$200〜$500価格帯・ドリンクバー付き）！",
            "🇻🇳 Tiếng Việt": "Nhà hàng lẩu cá nhân ấm cúng (tầm giá $200–$500) chọn bò/hải sản kèm nước uống miễn phí!",
            "🇹🇭 ภาษาไทย": "ร้านชาบูหม้อไฟส่วนตัวนั่งสบาย (ช่วงราคา $200–$500) เลือกเนื้อหรือซีฟู้ด ฟรีเครื่องดื่ม!"
        }
    },
    {
        "id": 8, "emoji": "🥩", "short": "🥩 Yakiniku", "name": "Taichung Premium Yakiniku 逢甲精緻燒肉餐廳",
        "tier": "🍽️ Restaurant & Café 餐廳咖啡廳", "badge": "badge-rest", "diet": "Halal / No Pork",
        "price": 580, "dist": 8, "rate": 4.9, "query": "逢甲 燒肉 餐廳",
        "desc": {
            "🇺🇸 English": "Upscale charcoal-grilled wagyu & seafood set restaurant ($500+ tier) — great for group celebrations!",
            "🇹🇼 繁體中文": "500元以上高級炭火燒肉套餐餐廳，嚴選和牛與海鮮拼盤，最適合同學聚餐慶祝！",
            "🇮🇩 Bahasa Indonesia": "Restoran BBQ arang premium paket wagyu & seafood (kelas $500+) — cocok untuk makan bareng teman!",
            "🇰🇷 한국어": "와규와 해산물 세트를 즐기는 프리미엄 숯불 야키니쿠 레스토랑 ($500 이상, 단체 모임 추천)!",
            "🇯🇵 日本語": "和牛と海鮮盛り合わせが楽しめる本格炭火焼肉レストラン（$500以上・打ち上げに最適）！",
            "🇻🇳 Tiếng Việt": "Nhà hàng nướng than hoa cao cấp set bò Wagyu & hải sản (trên $500) — lý tưởng để tụ tập!",
            "🇹🇭 ภาษาไทย": "ร้านปิ้งย่างถ่านพรีเมียมเซ็ตเนื้อวากิวและซีฟู้ด (ระดับ $500+) เหมาะสำหรับปาร์ตี้กับเพื่อน!"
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
bud_idx = st.sidebar.selectbox(T["bud"], range(len(T["bud_opts"])), format_func=lambda i: T["bud_opts"][i])

custom_min, custom_max = 0, 2000
if bud_idx == 5:
    sc1, sc2 = st.sidebar.columns(2)
    with sc1:
        custom_min = st.number_input(T["min_p"], min_value=0, max_value=2000, value=50, step=10)
    with sc2:
        custom_max = st.number_input(T["max_p"], min_value=0, max_value=5000, value=300, step=10)

tiers = st.sidebar.multiselect(T["tier"], T["tier_opts"], default=T["tier_opts"])
dist = st.sidebar.slider(T["dist"], 1, 15, 10)
diet_choice = st.sidebar.selectbox(T["diet"], T["diet_opts"])

def match_budget(price, idx):
    if idx == 0: return True
    if idx == 1: return price < 100
    if idx == 2: return 100 <= price <= 200
    if idx == 3: return 200 < price <= 500
    if idx == 4: return price > 500
    if idx == 5: return custom_min <= price <= custom_max
    return True

def match_diet(item_diet, choice):
    if choice == T["diet_opts"][0]: return True
    if "Halal" in choice: return item_diet in ["Halal / No Pork", "Vegetarian"]
    if "Vegetarian" in choice: return item_diet == "Vegetarian"
    return True

items = [x for x in st.session_state.food_data if match_budget(x["price"], bud_idx) and x["tier"] in tiers and x["dist"] <= dist and match_diet(x["diet"], diet_choice)]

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
                <span class="{x['badge']}">{x['tier']}</span>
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
            <p><span class="{x['badge']}">{x['tier']}</span> <span class="badge-diet">🌿 {x['diet']}</span> &nbsp; 💰 <b>${x['price']} NTD</b> &nbsp;|&nbsp; 🚶 <b>{x['dist']} mins</b> &nbsp;|&nbsp; ⭐ <b>{x['rate']}</b></p>
        </div>
        """, unsafe_allow_html=True)

with tab4:
    st.subheader(T["a_title"])
    st.write(T["a_desc"])
    with st.form("add_form", clear_on_submit=True):
        nn = st.text_input(T["fn"], placeholder="e.g., Taro Ball Milk Tea 芋圓鮮奶茶")
        c1, c2 = st.columns(2)
        with c1:
            nc = st.selectbox(T["fc"], T["tier_opts"])
            np = st.number_input(T["fp"], 20, 2000, 75, 5)
        with c2:
            nd = st.selectbox(T["fd"], ["Halal / No Pork", "Vegetarian", "Regular"])
            nw = st.number_input(T["fw"], 1, 20, 4)
        nr = st.text_input(T["fr"], placeholder="Chewy taro balls with fresh milk! Q彈芋圓鮮奶茶！")
        if st.form_submit_button(T["fsub"]) and nn.strip():
            bmap = {
                "🏪 Convenience Store 便利商店": "badge-cvs",
                "🍢 Street Food & Drinks 夜市小吃飲品": "badge-street",
                "🍽️ Restaurant & Café 餐廳咖啡廳": "badge-rest"
            }
            txt = nr.strip() or "Recommended by classmate! 同學推薦美食！"
            st.session_state.food_data.append({
                "id": max(x["id"] for x in st.session_state.food_data) + 1,
                "emoji": "🍽️", "short": f"🍽️ {nn[:12]}", "name": nn.strip(),
                "tier": nc, "badge": bmap.get(nc, "badge-street"), "diet": nd,
                "price": int(np), "dist": int(nw), "rate": 4.9,
                "query": f"逢甲 {nn.strip()}",
                "desc": {k: txt for k in LANGS}
            })
            st.success(T["fok"])
