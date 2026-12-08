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