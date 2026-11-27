kbc_questions = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"],
        "answer": "B",
        "prize": 1000
    },
    {
        "question": "Who wrote the Indian National Anthem?",
        "options": ["A. Bankim Chandra Chatterjee", "B. Rabindranath Tagore", "C. Sarojini Naidu", "D. Subhas Chandra Bose"],
        "answer": "B",
        "prize": 5000
    },
    {
        "question": "What is the currency of Japan?",
        "options": ["A. Yuan", "B. Won", "C. Yen", "D. Ringgit"],
        "answer": "C",
        "prize": 10000
    }
]

def q():
    Balance = 0
    for i in range(len(kbc_questions)):
        print(f"Q{i+1}> : {kbc_questions[i]["question"]}")
        print(f"{kbc_questions[i]["options"][0]}")
        print(f"{kbc_questions[i]["options"][1]}")
        print(f"{kbc_questions[i]["options"][2]}")
        print(f"{kbc_questions[i]["options"][3]}")
        Answer = str(input("ENTER THE OPTIONS : ").strip().upper())
        
        if Answer == kbc_questions[i]["answer"]:
            print("NICE!!")
            Balance += kbc_questions[i]["prize"]  
            print(f"Balance : ₹{Balance}")

        else:
            print("YOU LOSE!!")
            Balance = 0
            print(f"Final Balance : ₹{Balance}")
            break
q()