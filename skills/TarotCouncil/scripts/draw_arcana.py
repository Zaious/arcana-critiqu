import random
import sys

MAJOR_ARCANA = [
    ("0. The Fool", "全新的技術棧、毀滅性的重構。建議：不計代價，推倒重來。"),
    ("I. The Magician", "工具鏈的整合、萬能腳本。建議：過度工程可能是種美德。"),
    ("II. The High Priestess", "隱藏的邏輯、未說出口的需求。建議：等待直覺，暫緩實作。"),
    ("III. The Empress", "豐饒的產出、UI 的極致修飾。建議：優先考慮美學與用戶感官。"),
    ("IV. The Emperor", "極致的控制、嚴格的權限架構。建議：強化 RLS 與系統主權。"),
    ("V. The Hierophant", "傳統路徑、官方規範。建議：絕對服從官方文檔。"),
    ("VI. The Lovers", "功能的融合、API 的聯動。建議：建立兩個組件間的深度羈絆。"),
    ("VII. The Chariot", "強大的推進力、加速開發。建議：忽視細節，先達到 MVP 速度。"),
    ("VIII. Strength", "內在的優化、異步控制。建議：用柔韌的方式處理高負載。"),
    ("IX. The Hermit", "核心算法的修煉、離線模式。建議：與外部世界斷開，專注內在邏輯。"),
    ("X. Wheel of Fortune", "隨機性測試、變數重構。建議：引入不確定性來測試韌性。"),
    ("XI. Justice", "平衡、重構、公正。建議：重新分配系統預算。"),
    ("XII. The Hanged Man", "視角反轉、逆向工程。建議：從終點倒推過程。"),
    ("XIII. Death", "功能日落、代碼刪除。建議：刪除是最高級的優化。"),
    ("XIV. Temperance", "負載均衡、流量分配。建議：尋找完美的平衡點。"),
    ("XV. The Devil", "技術債的誘惑、速成方案。建議：接受短期的混亂以換取生存。"),
    ("XVI. The Tower", "系統崩潰、安全性破局。建議：主動製造崩潰，從灰燼中重生。"),
    ("XVII. The Star", "未來的希望、新功能的願景。建議：專注於那個最難實現的目標。"),
    ("XVIII. The Moon", "模糊的邊界、潛伏的 Bug。建議：在黑暗中潛行，不要輕易擴張。"),
    ("XIX. The Sun", "絕對的透明度、全量 Log。建議：讓一切無所遁形。"),
    ("XX. Judgement", "系統總結、最終審計。建議：進行一場全方位的復盤。"),
    ("XXI. The World", "完整的閉環、生態系統。建議：完成最後的一片拼圖。")
]

def draw(count=1):
    cards = random.sample(MAJOR_ARCANA, count)
    print("\n--- [ The Arcana Draw ] ---")
    for name, insight in cards:
        print(f"\n[Card]: {name}")
        print(f"[Insight]: {insight}")
    print("\n---------------------------\n")

if __name__ == "__main__":
    n = 1
    if len(sys.argv) > 1:
        try:
            n = int(sys.argv[1])
        except:
            pass
    draw(n)
