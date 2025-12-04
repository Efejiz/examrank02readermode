import os
import random
import time

# Renk kodları (Windows için bazen çalışmayabilir ama deniyoruz)
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
BLUE = '\033[94m'
RESET = '\033[0m'

BASE_DIR = r"C:\Users\Muhammed Efe\Desktop\exam\Exam-Rank-02_42"
IPUCU_FILE = "IPUCU.md"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def read_ipucu():
    try:
        with open(IPUCU_FILE, 'r', encoding='utf-8') as f:
            return f.read()
    except:
        return "İpucu dosyası bulunamadı."

def get_questions():
    questions = []
    for level in range(1, 5):
        level_path = os.path.join(BASE_DIR, f"Level {level}")
        if os.path.exists(level_path):
            for q_name in os.listdir(level_path):
                q_path = os.path.join(level_path, q_name)
                if os.path.isdir(q_path):
                    questions.append({
                        "name": q_name,
                        "level": level,
                        "path": q_path
                    })
    return questions

def show_question(q):
    clear_screen()
    print(f"{BLUE}=== SORU: {q['name']} (Level {q['level']}) ==={RESET}")
    
    # Subject oku
    subject_path = ""
    for f in os.listdir(q['path']):
        if "subject" in f:
            subject_path = os.path.join(q['path'], f)
            break
    
    if subject_path:
        print(f"\n{YELLOW}--- Konu Özeti ---{RESET}")
        try:
            with open(subject_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                # Sadece assignment ve expected files kısmını gösterelim (özet)
                lines = content.split('\n')
                for line in lines[:15]: # İlk 15 satır genellikle yeterli
                    print(line)
                print("...")
        except:
            print("Konu dosyası okunamadı.")
    else:
        print("Konu dosyası bulunamadı.")

    print(f"\n{GREEN}[1] Çözümü Göster (Kendi Dosyan){RESET}")
    print(f"{GREEN}[2] İpuçlarını Oku{RESET}")
    print(f"{GREEN}[3] Başka Soru Seç{RESET}")
    print(f"{GREEN}[4] Ana Menü{RESET}")
    
    choice = input("\nSeçiminiz: ")
    
    if choice == '1':
        show_solution(q)
    elif choice == '2':
        print("\n" + read_ipucu())
        input("\nDevam etmek için Enter'a bas...")
        show_question(q)
    elif choice == '3':
        return # Döngü tekrar edecek
    elif choice == '4':
        return "menu"

def show_solution(q):
    c_files = [f for f in os.listdir(q['path']) if f.endswith('.c')]
    if not c_files:
        print(f"{RED}Çözüm dosyası (.c) bulunamadı!{RESET}")
    else:
        print(f"\n{YELLOW}--- Sizin Çözümünüz ({c_files[0]}) ---{RESET}")
        with open(os.path.join(q['path'], c_files[0]), 'r') as f:
            print(f.read())
    
    input("\nDevam etmek için Enter'a bas...")
    show_question(q)

def main():
    while True:
        clear_screen()
        print(f"{BLUE}############################################{RESET}")
        print(f"{BLUE}#     42 EXAM RANK 02 - HIZLI ÇALIŞMA      #{RESET}")
        print(f"{BLUE}############################################{RESET}")
        print("\n1. Rastgele Soru Getir (Simülasyon)")
        print("2. Hile Kağıdını Oku (İPUÇLARI)")
        print("3. Tüm Soruları Listele")
        print("4. Çıkış")
        
        choice = input("\nSeçiminiz: ")
        
        if choice == '1':
            qs = get_questions()
            if qs:
                while True:
                    q = random.choice(qs)
                    res = show_question(q)
                    if res == "menu":
                        break
            else:
                print("Hiç soru bulunamadı!")
                time.sleep(2)
        
        elif choice == '2':
            clear_screen()
            print(read_ipucu())
            input("\nAna menüye dönmek için Enter'a bas...")
            
        elif choice == '3':
            qs = get_questions()
            for q in qs:
                print(f"L{q['level']} - {q['name']}")
            input("\nDevam etmek için Enter'a bas...")
            
        elif choice == '4':
            print("Başarılar! Bol şans.")
            break

if __name__ == "__main__":
    main()
