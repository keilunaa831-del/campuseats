import streamlit as st
import streamlit.components.v1 as components
import json
import os
import urllib.parse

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

# Kamus 7 Bahasa (Inggris, Mandarin Tradisional, Indonesia, Korea, Jepang, Vietnam, Thailand)
LANGS = {
    "🇺🇸 English": {
        "title": "🍢 CampusEats: Multilingual Campus Food Recommendation System",
        "subtitle": "💛 Find bright, tasty street food & drinks near Feng Chia University! 💛",
        "filters": "🍋 Smart Filters",
        "budget": "💰 Max Budget (NTD)",
        "dist": "🚶 Max Distance (mins)",
        "cat_label": "🍴 Category",
        "diet_label": "🥗 Dietary Preference",
        "diet_opts": ["All", "Halal", "No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Discover", "🎡 2. Spin the Wheel", "❤️ 3. Favorites", "➕ 4. Add Spot"],
        "showing": "✨ Showing {n} spots",
        "sort_by": "🔃 Sort By",
        "sort_opts": ["⭐ Highest Rated", "💰 Lowest Price", "🚶 Closest Distance"],
        "maps_btn": "📍 Open in Google Maps",
        "save_btn": "❤️ Save to Favorites",
        "remove_btn": "💔 Remove Favorite",
        "toast_save": "❤️ Saved to Favorites! ✨",
        "toast_rem": "💔 Removed from Favorites!",
        "wheel_title": "🎡 Spin the Wheel! Random Food Picker",
        "wheel_desc": "🔊 Turn on your volume for suspenseful ticking & winning fanfare!",
        "wheel_btn": "🎲 SPIN THE WHEEL!",
        "wheel_win": "🎉 Today's Lucky Pick:",
        "no_items": "No items match your current filters!",
        "fav_title": "❤️ My Saved Favorites",
        "fav_empty": "💛 No favorites saved yet. Go to Tab 1 and click 'Save to Favorites'!",
        "add_title": "➕ Recommend a New Campus Food Spot",
        "add_desc": "Share your favorite food near campus with your classmates!",
        "f_name": "Food / Stall Name",
        "f_cat": "Category",
        "f_diet": "Dietary Tag",
        "f_price": "Price (NTD)",
        "f_dist": "Walking Time (mins)",
        "f_rev": "Short Review",
        "f_submit": "🚀 Add to CampusEats",
        "f_success": "✅ Added! Check Tab 1 or Spin the Wheel!"
    },
    "🇹🇼 繁體中文": {
        "title": "🍢 CampusEats：校園多語言美食推薦系統",
        "subtitle": "💛 尋找逢甲大學周邊超人氣美食與飲品！ 💛",
        "filters": "🍋 智慧篩選",
        "budget": "💰 最高預算 (NTD)",
        "dist": "🚶 最遠步行距離 (分鐘)",
        "cat_label": "🍴 美食分類",
        "diet_label": "🥗 飲食偏好",
        "diet_opts": ["全部 (All)", "Halal 清真", "No Pork 不含豬肉", "Vegetarian 素食"],
        "tabs": ["🍽️ 1. 探索美食", "🎡 2. 美食轉盤", "❤️ 3. 我的最愛", "➕ 4. 推薦新美食"],
        "showing": "✨ 共顯示 {n} 間推薦美食",
        "sort_by": "🔃 排序方式",
        "sort_opts": ["⭐ 最高評分", "💰 最低價格", "🚶 最近距離"],
        "maps_btn": "📍 在 Google 地圖開啟",
        "save_btn": "❤️ 加入我的最愛",
        "remove_btn": "💔 取消收藏",
        "toast_save": "❤️ 已加入我的最愛！ ✨",
        "toast_rem": "💔 已從最愛移除！",
        "wheel_title": "🎡 幸運美食大轉盤！",
        "wheel_desc": "🔊 開啟音量享受緊張刺激的轉盤音效與中獎音樂！",
        "wheel_btn": "🎲 開始轉盤！",
        "wheel_win": "🎉 今日幸運推薦：",
        "no_items": "目前篩選條件下沒有符合的美食！",
        "fav_title": "❤️ 我的最愛美食清單",
        "fav_empty": "💛 尚未收藏任何美食，快去「探索美食」點擊收藏吧！",
        "add_title": "➕ 推薦校園周邊新美食",
        "add_desc": "把你的逢甲口袋名單分享給全班同學吧！",
        "f_name": "美食 / 攤位名稱",
        "f_cat": "分類",
        "f_diet": "飲食標籤",
        "f_price": "價格 (NTD)",
        "f_dist": "步行時間 (分鐘)",
        "f_rev": "簡短評價",
        "f_submit": "🚀 新增至推薦清單",
        "f_success": "✅ 新增成功！快去探索美食或轉盤看看吧！"
    },
    "🇮🇩 Bahasa Indonesia": {
        "title": "🍢 CampusEats: Sistem Rekomendasi Kuliner Kampus",
        "subtitle": "💛 Temukan jajanan & minuman enak di sekitar Universitas Feng Chia! 💛",
        "filters": "🍋 Filter Pintar",
        "budget": "💰 Budget Maksimal (NTD)",
        "dist": "🚶 Jarak Jalan Maksimal (menit)",
        "cat_label": "🍴 Kategori",
        "diet_label": "🥗 Preferensi Diet",
        "diet_opts": ["Semua (All)", "Halal", "No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Jelajahi", "🎡 2. Putar Roda", "❤️ 3. Favorit", "➕ 4. Tambah Menu"],
        "showing": "✨ Menampilkan {n} tempat makan",
        "sort_by": "🔃 Urutkan",
        "sort_opts": ["⭐ Rating Tertinggi", "💰 Harga Termurah", "🚶 Jarak Terdekat"],
        "maps_btn": "📍 Buka di Google Maps",
        "save_btn": "❤️ Simpan ke Favorit",
        "remove_btn": "💔 Hapus Favorit",
        "toast_save": "❤️ Tersimpan di Favorit! ✨",
        "toast_rem": "💔 Dihapus dari Favorit!",
        "wheel_title": "🎡 Spin the Wheel! Roda Keberuntungan Makanan",
        "wheel_desc": "🔊 Nyalakan volume untuk efek suara detak & fanfare kemenangan!",
        "wheel_btn": "🎲 PUTAR RODA!",
        "wheel_win": "🎉 Pilihan Beruntung Hari Ini:",
        "no_items": "Tidak ada makanan yang cocok dengan filter kamu!",
        "fav_title": "❤️ Daftar Favorit Saya",
        "fav_empty": "💛 Belum ada favorit tersimpan. Buka Tab 1 dan klik 'Simpan ke Favorit'!",
        "add_title": "➕ Rekomendasikan Kuliner Kampus Baru",
        "add_desc": "Bagikan makanan favoritmu di sekitar kampus ke teman sekelas!",
        "f_name": "Nama Makanan / Kedai",
        "f_cat": "Kategori",
        "f_diet": "Label Diet",
        "f_price": "Harga (NTD)",
        "f_dist": "Waktu Jalan Kaki (menit)",
        "f_rev": "Ulasan Singkat",
        "f_submit": "🚀 Tambahkan ke CampusEats",
        "f_success": "✅ Berhasil ditambahkan! Cek Tab 1 atau Roda Putar!"
    },
    "🇰🇷 한국어": {
        "title": "🍢 CampusEats: 다국어 캠퍼스 맛집 추천 시스템",
        "subtitle": "💛 펑자대학교 근처 인기 길거리 음식과 음료를 찾아보세요! 💛",
        "filters": "🍋 스마트 필터",
        "budget": "💰 최대 예산 (NTD)",
        "dist": "🚶 최대 도보 거리 (분)",
        "cat_label": "🍴 카테고리",
        "diet_label": "🥗 식단 옵션",
        "diet_opts": ["전체 (All)", "Halal 할랄", "No Pork 돼지고기 없음", "Vegetarian 채식"],
        "tabs": ["🍽️ 1. 맛집 탐색", "🎡 2. 룰렛 돌리기", "❤️ 3. 즐겨찾기", "➕ 4. 맛집 추가"],
        "showing": "✨ 총 {n}개의 맛집 표시 중",
        "sort_by": "🔃 정렬 기준",
        "sort_opts": ["⭐ 평점 높은순", "💰 가격 낮은순", "🚶 거리 가까운순"],
        "maps_btn": "📍 Google 지도에서 열기",
        "save_btn": "❤️ 즐겨찾기 저장",
        "remove_btn": "💔 즐겨찾기 삭제",
        "toast_save": "❤️ 즐겨찾기에 저장되었습니다! ✨",
        "toast_rem": "💔 즐겨찾기에서 삭제되었습니다!",
        "wheel_title": "🎡 오늘 뭐 먹지? 행운의 음식 룰렛!",
        "wheel_desc": "🔊 긴장감 넘치는 룰렛 효과음과 당첨 팡파르를 위해 소리를 켜세요!",
        "wheel_btn": "🎲 룰렛 돌리기!",
        "wheel_win": "🎉 오늘의 행운 추천 메뉴:",
        "no_items": "현재 필터 조건에 맞는 음식이 없습니다!",
        "fav_title": "❤️ 내가 저장한 맛집 목록",
        "fav_empty": "💛 아직 저장된 맛집이 없습니다. 첫 번째 탭에서 저장해 보세요!",
        "add_title": "➕ 새로운 캠퍼스 맛집 추천하기",
        "add_desc": "학교 근처 나만의 맛집을 반 친구들과 공유해 보세요!",
        "f_name": "음식 / 가게 이름",
        "f_cat": "카테고리",
        "f_diet": "식단 태그",
        "f_price": "가격 (NTD)",
        "f_dist": "도보 시간 (분)",
        "f_rev": "한줄 리뷰",
        "f_submit": "🚀 맛집 목록에 추가",
        "f_success": "✅ 추가 완료! 탐색 탭이나 룰렛에서 확인하세요!"
    },
    "🇯🇵 日本語": {
        "title": "🍢 CampusEats：多言語キャンパスグルメ推薦システム",
        "subtitle": "💛 逢甲大学周辺の人気ストリートフード＆ドリンクを見つけよう！ 💛",
        "filters": "🍋 スマートフィルター",
        "budget": "💰 最大予算 (NTD)",
        "dist": "🚶 最大徒歩時間 (分)",
        "cat_label": "🍴 カテゴリー",
        "diet_label": "🥗 食事制限・タグ",
        "diet_opts": ["すべて (All)", "Halal ハラール", "No Pork 豚肉なし", "Vegetarian ベジタリアン"],
        "tabs": ["🍽️ 1. グルメを探す", "🎡 2. ルーレット", "❤️ 3. お気に入り", "➕ 4. お店を追加"],
        "showing": "✨ {n} 件のおすすめを表示中",
        "sort_by": "🔃 並び替え",
        "sort_opts": ["⭐ 評価が高い順", "💰 価格が安い順", "🚶 距離が近い順"],
        "maps_btn": "📍 Googleマップで開く",
        "save_btn": "❤️ お気に入りに保存",
        "remove_btn": "💔 お気に入り解除",
        "toast_save": "❤️ お気に入りに保存しました！ ✨",
        "toast_rem": "💔 お気に入りから削除しました！",
        "wheel_title": "🎡 グルメ回転ルーレット！",
        "wheel_desc": "🔊 ドキドキの回転音とファンファーレを楽しむため音量をオンにしてね！",
        "wheel_btn": "🎲 ルーレットを回す！",
        "wheel_win": "🎉 今日のラッキーグルメ：",
        "no_items": "現在のフィルター条件に一致するお店がありません！",
        "fav_title": "❤️ 保存したお気に入りリスト",
        "fav_empty": "💛 まだお気に入りがありません。「グルメを探す」タブから保存しよう！",
        "add_title": "➕ 新しいキャンパスグルメを推薦",
        "add_desc": "大学周辺のお気に入りのお店をクラスメイトにシェアしよう！",
        "f_name": "料理名 / お店の名前",
        "f_cat": "カテゴリー",
        "f_diet": "食事タグ",
        "f_price": "価格 (NTD)",
        "f_dist": "徒歩時間 (分)",
        "f_rev": "ひとことレビュー",
        "f_submit": "🚀 リストに追加する",
        "f_success": "✅ 追加しました！一覧やルーレットで確認してね！"
    },
    "🇻🇳 Tiếng Việt": {
        "title": "🍢 CampusEats: Hệ Thống Gợi Ý Ẩm Thực Đa Ngôn Ngữ",
        "subtitle": "💛 Khám phá đồ ăn vặt & thức uống ngon quanh Đại học Phùng Giáp! 💛",
        "filters": "🍋 Bộ Lọc Thông Minh",
        "budget": "💰 Ngân Sách Tối Đa (NTD)",
        "dist": "🚶 Khoảng Cách Đi Bộ (phút)",
        "cat_label": "🍴 Danh Mục",
        "diet_label": "🥗 Chế Độ Ăn",
        "diet_opts": ["Tất cả (All)", "Halal", "No Pork", "Vegetarian"],
        "tabs": ["🍽️ 1. Khám Phá", "🎡 2. Vòng Quay", "❤️ 3. Yêu Thích", "➕ 4. Thêm Quán"],
        "showing": "✨ Hiển thị {n} địa điểm gợi ý",
        "sort_by": "🔃 Sắp Xếp Theo",
        "sort_opts": ["⭐ Đánh Giá Cao Nhất", "💰 Giá Thấp Nhất", "🚶 Gần Nhất"],
        "maps_btn": "📍 Mở trên Google Maps",
        "save_btn": "❤️ Lưu Yêu Thích",
        "remove_btn": "💔 Bỏ Yêu Thích",
        "toast_save": "❤️ Đã lưu vào Yêu thích! ✨",
        "toast_rem": "💔 Đã xóa khỏi Yêu thích!",
        "wheel_title": "🎡 Vòng Quay May Mắn Chọn Món!",
        "wheel_desc": "🔊 Bật âm thanh để nghe tiếng quay hồi hộp và nhạc chiến thắng!",
        "wheel_btn": "🎲 QUAY NGAY!",
        "wheel_win": "🎉 Món Ngon May Mắn Hôm Nay:",
        "no_items": "Không có món nào phù hợp với bộ lọc hiện tại!",
        "fav_title": "❤️ Danh Sách Yêu Thích Của Tôi",
        "fav_empty": "💛 Chưa có món yêu thích nào. Hãy vào Tab 1 và nhấn 'Lưu Yêu Thích'!",
        "add_title": "➕ Gợi Ý Quán Ăn Mới Quanh Trường",
        "add_desc": "Chia sẻ món ngon yêu thích của bạn với các bạn cùng lớp!",
        "f_name": "Tên Món / Quán Ăn",
        "f_cat": "Danh Mục",
        "f_diet": "Nhãn Chế Độ Ăn",
        "f_price": "Giá (NTD)",
        "f_dist": "Thời Gian Đi Bộ (phút)",
        "f_rev": "Đánh Giá Ngắn",
        "f_submit": "🚀 Thêm vào CampusEats",
        "f_success": "✅ Đã thêm thành công! Kiểm tra ở Tab 1 hoặc Vòng Quay nhé!"
    },
    "🇹🇭 ภาษาไทย": {
        "title": "🍢 CampusEats: ระบบแนะนำอาหารรอบมหาวิทยาลัยหลายภาษา",
        "subtitle": "💛 ค้นหาสตรีทฟู้ดและเครื่องดื่มสุดอร่อยรอบมหาวิทยาลัยเฟิ่งเจี่ย! 💛",
        "filters": "🍋 ตัวกรองอัจฉริยะ",
        "budget": "💰 งบประมาณสูงสุด (NTD)",
        "dist": "🚶 ระยะทางเดินสูงสุด (นาที)",
        "cat_label": "🍴 หมวดหมู่",
        "diet_label": "🥗 ประเภทอาหาร",
        "diet_opts": ["ทั้งหมด (All)", "Halal ฮาลาล", "No Pork ไม่มีหมู", "Vegetarian มังสวิรัติ"],
        "tabs": ["🍽️ 1. สำรวจเมนู", "🎡 2. วงล้อสุ่มอาหาร", "❤️ 3. รายการโปรด", "➕ 4. แนะนำร้านใหม่"],
        "showing": "✨ แสดง {n} ร้านแนะนำ",
        "sort_by": "🔃 เรียงตาม",
        "sort_opts": ["⭐ คะแนนสูงสุด", "💰 ราคาถูกที่สุด", "🚶 ใกล้ที่สุด"],
        "maps_btn": "📍 เปิดใน Google Maps",
        "save_btn": "❤️ บันทึกรายการโปรด",
        "remove_btn": "💔 ลบออกจากรายการโปรด",
        "toast_save": "❤️ บันทึกลงรายการโปรดแล้ว! ✨",
        "toast_rem": "💔 ลบออกจากรายการโปรดแล้ว!",
        "wheel_title": "🎡 วงล้อเสี่ยงทายเมนูอาหาร!",
        "wheel_desc": "🔊 เปิดเสียงเพื่อลุ้นไปกับเสียงติ๊กๆ และเสียงดนตรีฉลอง!",
        "wheel_btn": "🎲 หมุนวงล้อเลย!",
        "wheel_win": "🎉 เมนูนำโชควันนี้:",
        "no_items": "ไม่มีเมนูที่ตรงกับตัวกรองของคุณ!",
        "fav_title": "❤️ รายการโปรดของฉัน",
        "fav_empty": "💛 ยังไม่มีรายการโปรด ไปที่แท็บ 1 แล้วกด 'บันทึกรายการโปรด' ได้เลย!",
        "add_title": "➕ แนะนำร้านอร่อยใหม่รอบมหาลัย",
        "add_desc": "แชร์ร้านโปรดของคุณรอบมหาลัยให้เพื่อนร่วมชั้นรู้!",
        "f_name": "ชื่ออาหาร / ชื่อร้าน",
        "f_cat": "หมวดหมู่",
        "f_diet": "ป้ายกำกับอาหาร",
        "f_price": "ราคา (NTD)",
        "f_dist": "เวลาเดิน (นาที)",
        "f_rev": "รีวิวสั้นๆ",
        "f_submit": "🚀 เพิ่มลงใน CampusEats",
        "f_success": "✅ เพิ่มเรียบร้อย! ดูได้ที่แท็บ 1 หรือวงล้อสุ่มอาหาร!"
    }
}

# CSS Tema Sunny Citrus & Mint (Tanpa Pink)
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
        margin-bottom: 10px;
        box-shadow: 0 6px 0px #FFE082, 0 8px 16px rgba(255, 160, 0, 0.1);
    }
    .badge-snack {
        display: inline-block;
        background-color: #FFF3CD;
        color: #B5651D;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: bold;
        border: 1px solid #FFE082;
        margin-right: 6px;
        margin-bottom: 8px;
    }
    .badge-drink {
        display: inline-block;
        background-color: #D4EDDA;
        color: #155724;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: bold;
        border: 1px solid #C3E6CB;
        margin-right: 6px;
        margin-bottom: 8px;
    }
    .badge-halal {
        display: inline-block;
        background-color: #D1ECF1;
        color: #0C5460;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: bold;
        border: 1px solid #BEE5EB;
        margin-right: 6px;
        margin-bottom: 8px;
    }
    .badge-diet {
        display: inline-block;
        background-color: #E8F5E9;
        color: #2E7D32;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: bold;
        border: 1px solid #C8E6C9;
        margin-bottom: 8px;
    }
    .stButton > button {
        background: linear-gradient(90deg, #FF9800 0%, #FFB300 100%);
        color: white !important;
        border: 2px solid #F57C00;
        border-radius: 999px;
        padding: 6px 18px;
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
        padding: 10px 16px !important;
        margin-right: 6px !important;
        border: 2px solid #FFD54F !important;
    }
    button[data-baseweb="tab"] p {
        color: #E65100 !important;
        font-weight: bold !important;
        font-size: 0.98rem !important;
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

DEFAULT_DATA = [
    {"id": 1, "emoji": "🐙", "short": "🐙 Takoyaki", "name": "Osaka Takoyaki 日式章魚燒", "cat": "Snacks 夜市小吃", "badge": "badge-snack", "diet": "No Pork", "price": 65, "dist": 3, "rate": 4.8, "query": "逢甲夜市 日式章魚燒", "rev": "Crispy outside, soft inside! 外酥內軟！"},
    {"id": 2, "emoji": "🍹", "short": "🍹 Fruit Juice", "name": "Fresh Fruit Juice 現打果汁", "cat": "Drinks 飲料果汁", "badge": "badge-drink", "diet": "Vegetarian", "price": 55, "dist": 2, "rate": 4.7, "query": "逢甲夜市 現打果汁", "rev": "100% real fruit, super fresh! 真材實料！"},
    {"id": 3, "emoji": "🦀", "short": "🦀 Crabstick", "name": "King Crabstick 炙燒蟹肉棒", "cat": "Snacks 夜市小吃", "badge": "badge-snack", "diet": "No Pork", "price": 80, "dist": 4, "rate": 4.9, "query": "逢甲夜市 炙燒蟹肉棒", "rev": "Mentaiko flavor is the best! 明太子超讚！"},
    {"id": 4, "emoji": "🍗", "short": "🍗 Fried Chicken", "name": "Crispy Fried Chicken 黃金炸雞", "cat": "Snacks 夜市小吃", "badge": "badge-snack", "diet": "No Pork", "price": 90, "dist": 4, "rate": 4.8, "query": "逢甲夜市 炸雞", "rev": "Super crispy and juicy! 外皮酥脆多汁！"},
    {"id": 5, "emoji": "🧋", "short": "🧋 Bubble Tea", "name": "Bubble Tea Lab 珍珠奶茶", "cat": "Drinks 飲料果汁", "badge": "badge-drink", "diet": "Vegetarian", "price": 65, "dist": 2, "rate": 4.8, "query": "逢甲大學 珍珠奶茶", "rev": "Chewy boba right by the gate! 珍珠超Q彈！"},
    {"id": 6, "emoji": "🥙", "short": "🥙 Halal Kebab", "name": "Halal Kebab 清真沙威瑪", "cat": "Halal 清真料理", "badge": "badge-halal", "diet": "Halal", "price": 110, "dist": 6, "rate": 4.7, "query": "逢甲 清真 沙威瑪", "rev": "Filling & Halal-friendly! 份量十足又清真！"},
]

if "food_data" not in st.session_state:
    st.session_state.food_data = DEFAULT_DATA.copy()

if "fav" not in st.session_state:
    st.session_state.fav = load_favs()

if "trigger_hearts" not in st.session_state:
    st.session_state.trigger_hearts = False

# Animasi Hati Terbang saat Save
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

# Sidebar: Pemilih 7 Bahasa & Filter
selected_lang = st.sidebar.selectbox("🌐 Language / 語言 / Bahasa", list(LANGS.keys()))
T = LANGS[selected_lang]

st.title(T["title"])
st.markdown(f"**{T['subtitle']}**")
st.divider()

st.sidebar.header(T["filters"])
budget = st.sidebar.slider(T["budget"], 50, 150, 130, 5)
dist = st.sidebar.slider(T["dist"], 1, 10, 8)
all_cats = ["Snacks 夜市小吃", "Drinks 飲料果汁", "Halal 清真料理"]
cats = st.sidebar.multiselect(T["cat_label"], all_cats, default=all_cats)
diet_choice = st.sidebar.selectbox(T["diet_label"], T["diet_opts"])

def match_diet(item_diet, choice):
    if "All" in choice or "全部" in choice or "Semua" in choice or "전체" in choice or "すべて" in choice or "Tất cả" in choice or "ทั้งหมด" in choice:
        return True
    if "Halal" in choice:
        return item_diet == "Halal"
    if "No Pork" in choice:
        return item_diet in ["No Pork", "Halal", "Vegetarian"]
    if "Vegetarian" in choice:
        return item_diet == "Vegetarian"
    return True

items = [
    x for x in st.session_state.food_data
    if x["price"] <= budget and x["dist"] <= dist and x["cat"] in cats and match_diet(x["diet"], diet_choice)
]

tab1, tab2, tab3, tab4 = st.tabs([
    T["tabs"][0],
    T["tabs"][1],
    f"{T['tabs'][2]} ({len(st.session_state.fav)})",
    T["tabs"][3]
])

with tab1:
    c_info, c_sort = st.columns([2, 1])
    with c_info:
        st.caption(T["showing"].format(n=len(items)))
    with c_sort:
        sort_choice = st.selectbox(T["sort_by"], T["sort_opts"], label_visibility="collapsed")

    if sort_choice == T["sort_opts"][0]:
        items = sorted(items, key=lambda x: x["rate"], reverse=True)
    elif sort_choice == T["sort_opts"][1]:
        items = sorted(items, key=lambda x: x["price"])
    else:
        items = sorted(items, key=lambda x: x["dist"])

    cols = st.columns(2)
    for i, x in enumerate(items):
        with cols[i % 2]:
            maps_url = f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(x['query'])}"
            st.markdown(f"""
            <div class="food-card">
                <span class="{x['badge']}">{x['cat']}</span>
                <span class="badge-diet">🌿 {x['diet']}</span>
                <h3>{x['emoji']} {x['name']}</h3>
                <p>⭐ <b>{x['rate']}</b> &nbsp;|&nbsp; 💰 <b>${x['price']} NTD</b> &nbsp;|&nbsp; 🚶 <b>{x['dist']} mins</b></p>
                <p style="color:#635338; font-size:0.92rem;">💬 "{x['rev']}"</p>
            </div>
            """, unsafe_allow_html=True)

            b1, b2 = st.columns(2)
            with b1:
                is_fav = x["id"] in st.session_state.fav
                btn_label = T["remove_btn"] if is_fav else T["save_btn"]
                if st.button(btn_label, key=f"f{x['id']}"):
                    if is_fav:
                        st.session_state.fav.remove(x["id"])
                        st.toast(T["toast_rem"])
                    else:
                        st.session_state.fav.append(x["id"])
                        st.session_state.trigger_hearts = True
                        st.toast(T["toast_save"])
                    save_favs(st.session_state.fav)
                    st.rerun()
            with b2:
                st.link_button(T["maps_btn"], maps_url)

with tab2:
    st.subheader(T["wheel_title"])
    st.write(T["wheel_desc"])
    if not items:
        st.warning(T["no_items"])
    else:
        wheel_items_json = json.dumps(items)
        btn_txt = T["wheel_btn"]
        win_txt = T["wheel_win"]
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
                font-weight:bold; cursor:pointer; box-shadow:0 5px 0px #E65100;">
                {btn_txt}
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
                        resBox.innerHTML = `{win_txt}<br><span style="font-size:22px; color:#E65100;">${{winner.emoji}} ${{winner.name}}</span><br>💰 $${{winner.price}} NTD &nbsp;|&nbsp; 🚶 ${{winner.dist}} mins`;
                    }}
                }}
                requestAnimationFrame(animate);
            }}

            drawWheel();
        </script>
        """
        components.html(wheel_html, height=540)

with tab3:
    st.subheader(T["fav_title"])
    favs = [x for x in st.session_state.food_data if x["id"] in st.session_state.fav]
    if not favs:
        st.info(T["fav_empty"])
    for x in favs:
        st.markdown(f"""
        <div class="food-card">
            <h4>❤️ {x['emoji']} {x['name']}</h4>
            <p><span class="{x['badge']}">{x['cat']}</span> <span class="badge-diet">🌿 {x['diet']}</span> &nbsp; 💰 <b>${x['price']} NTD</b> &nbsp;|&nbsp; 🚶 <b>{x['dist']} mins</b> &nbsp;|&nbsp; ⭐ <b>{x['rate']}</b></p>
        </div>
        """, unsafe_allow_html=True)

with tab4:
    st.subheader(T["add_title"])
    st.write(T["add_desc"])
    with st.form("add_food_form", clear_on_submit=True):
        new_name = st.text_input(T["f_name"], placeholder="e.g., Sweet Potato Balls 地瓜球")
        c1, c2 = st.columns(2)
        with c1:
            new_cat = st.selectbox(T["f_cat"], all_cats)
            new_price = st.number_input(T["f_price"], min_value=20, max_value=300, value=60, step=5)
        with c2:
            new_diet = st.selectbox(T["f_diet"], ["No Pork", "Halal", "Vegetarian", "Regular"])
            new_dist = st.number_input(T["f_dist"], min_value=1, max_value=20, value=3)
        new_rev = st.text_input(T["f_rev"], placeholder="Crispy & chewy! 超Q彈好吃！")
        submitted = st.form_submit_button(T["f_submit"])
        if submitted and new_name.strip():
            badge_map = {"Snacks 夜市小吃": "badge-snack", "Drinks 飲料果汁": "badge-drink", "Halal 清真料理": "badge-halal"}
            new_id = max(x["id"] for x in st.session_state.food_data) + 1
            st.session_state.food_data.append({
                "id": new_id,
                "emoji": "🍽️",
                "short": f"🍽️ {new_name[:12]}",
                "name": new_name.strip(),
                "cat": new_cat,
                "badge": badge_map.get(new_cat, "badge-snack"),
                "diet": new_diet,
                "price": int(new_price),
                "dist": int(new_dist),
                "rate": 4.9,
                "query": f"逢甲夜市 {new_name.strip()}",
                "rev": new_rev.strip() or "Recommended by classmate! 同學強力推薦！"
            })
            st.success(T["f_success"])
