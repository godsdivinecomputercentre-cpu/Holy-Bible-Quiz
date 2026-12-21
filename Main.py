import random
import time

# HOLY SCRIPTURE QUIZ GAME PRO - UPGRADED

questions = [
    # EASY - LEVEL 1
    {"level": "Easy", "cat": "Light", "q": "Who said 'I am the light of the world'?", "options": ["A. Moses", "B. Jesus", "C. Paul", "D. John"], "answer": "B", "verse": "John 8:12"},
    {"level": "Easy", "cat": "Thanksgiving", "q": "'Enter into his gates with thanksgiving' is?", "options": ["A. Psalm 100:4", "B. Psalm 23:1", "C. John 1:1", "D. Genesis 1:1"], "answer": "A", "verse": "Psalm 100:4"},
    {"level": "Easy", "cat": "Old Testament", "q": "Who built the ark?", "options": ["A. Abraham", "B. Noah", "C. David", "D. Joseph"], "answer": "B", "verse": "Genesis 6:14"},
    {"level": "Easy", "cat": "New Testament", "q": "Where was Jesus born?", "options": ["A. Nazareth", "B. Jerusalem", "C. Bethlehem", "D. Egypt"], "answer": "C", "verse": "Matthew 2:1"},
    {"level": "Easy", "cat": "Light", "q": "'Thy word is a lamp unto my feet' is?", "options": ["A. Psalm 119:105", "B. Psalm 27:1", "C. Isaiah 60:1", "D. John 1:5"], "answer": "A", "verse": "Psalm 119:105"},

    # MEDIUM - LEVEL 2
    {"level": "Medium", "cat": "Thanksgiving", "q": "'In every thing give thanks' is found in?", "options": ["A. Romans 8:28", "B. 1 Thess 5:18", "C. Psalm 107:1", "D. Eph 5:20"], "answer": "B", "verse": "1 Thessalonians 5:18"},
    {"level": "Medium", "cat": "Light", "q": "'For thou wilt light my candle' is?", "options": ["A. Psalm 18:28", "B. Exodus 13:21", "C. Matthew 5:14", "D. Micah 7:8"], "answer": "A", "verse": "Psalm 18:28"},
    {"level": "Medium", "cat": "Old Testament", "q": "Who was swallowed by a great fish?", "options": ["A. Daniel", "B. Elijah", "C. Jonah", "D. Peter"], "answer": "C", "verse": "Jonah 1:17"},
    {"level": "Medium", "cat": "New Testament", "q": "Who denied Jesus three times?", "options": ["A. Judas", "B. Thomas", "C. Andrew", "D. Peter"], "answer": "D", "verse": "Matthew 26:75"},
    {"level": "Medium", "cat": "Light", "q": "'Arise, shine; for thy light is come' is?", "options": ["A. John 1:5", "B. Isaiah 60:1", "C. Psalm 103:2", "D. Lev 6:13"], "answer": "B", "verse": "Isaiah 60:1"},

    # HARD - LEVEL 3
    {"level": "Hard", "cat": "Thanksgiving", "q": "Who thanked God inside the fish belly?", "options": ["A. Jonah", "B. David", "C. Paul", "D. Hannah"], "answer": "A", "verse": "Jonah 2:9 - I will sacrifice with the voice of thanksgiving"},
    {"level": "Hard", "cat": "Light", "q": "'Seven lamps of fire before the throne' is in?", "options": ["A. Exodus 25", "B. Revelation 4:5", "C. Zechariah 4", "D. Daniel 7"], "answer": "B", "verse": "Revelation 4:5"},
    {"level": "Hard", "cat": "Old Testament", "q": "'The fire shall ever be burning upon the altar' is?", "options": ["A. Leviticus 6:13", "B. Numbers 9:15", "C. Exodus 13:21", "D. 1 Kings 18"], "answer": "A", "verse": "Leviticus 6:13"},
    {"level": "Hard", "cat": "New Testament", "q": "Jesus thanked the Father before raising who?", "options": ["A. Jairus daughter", "B. Widow's son", "C. Lazarus", "D. Tabitha"], "answer": "C", "verse": "John 11:41 - Father, I thank thee that thou hast heard me"},
    {"level": "Hard", "cat": "Thanksgiving", "q": "Which king's army won by singing thanksgiving?", "options": ["A. David", "B. Jehoshaphat", "C. Solomon", "D. Hezekiah"], "answer": "B", "verse": "2 Chronicles 20:22"},
]

def play():
    print("======================================")
    print("  HOLY SCRIPTURE QUIZ GAME PRO")
    print("  Light | Thanksgiving | Bible Knowledge")
    print("======================================")
    name = input("Enter your name: ")
    print(f"\nWelcome {name}!")
    print("Rules: 20 seconds per question")
    print("Type L for 50:50 Lifeline (1 time only)\n")
    input("Press ENTER to start...")

    random.shuffle(questions)
    score = 0
    lifeline = 1

    for i, q in enumerate(questions, 1):
        print(f"\n--- Question {i}/15 | {q['level']} | {q['cat']} ---")
        print(q["q"])
        for opt in q["options"]:
            print(opt)

        start = time.time()
        ans = input("Your answer (A/B/C/D or L): ").upper().strip()

        # Lifeline
        if ans == "L" and lifeline > 0:
            lifeline -= 1
            wrong = [x for x in ["A","B","C","D"] if x != q["answer"]]
            remove = random.sample(wrong, 2)
            print(f"50:50 Lifeline! Removed: {remove}")
            print(f"Remaining: {q['answer']} and {[x for x in ['A','B','C','D'] if x not in remove and x != q['answer']][0]}")
            ans = input("Now your final answer: ").upper().strip()
        elif ans == "L":
            print("No lifeline left!")
            ans = input("Your answer: ").upper().strip()

        time_taken = time.time() - start

        if time_taken > 20:
            print(f"⏰ Time up! You took {int(time_taken)} seconds")
            print(f"Correct answer was {q['answer']}")
        elif ans == q["answer"]:
            print(f"Correct! ✅ ({int(time_taken)}s)")
            # Bonus point for fast answer
            if time_taken < 5:
                print("⚡ Fast bonus +1 point!")
                score += 2
            else:
                score += 1
        else:
            print(f"Wrong ❌ Correct answer is {q['answer']}")

        print("📖 " + q["verse"])
        print("-" * 40)

    print("\n========== FINAL RESULT ==========")
    print(f"{name}, your score: {score} points")

    if score >= 18:
        print("🏆 RANK: BIBLE SCHOLAR")
    elif score >= 12:
        print("🌟 RANK: WORD WARRIOR")
    elif score >= 7:
        print("👍 RANK: SCRIPTURE STUDENT")
    else:
        print("🙏 RANK: BEGINNER - Keep reading daily")

    print("\nPsalm 100:4 - Enter into his gates with thanksgiving")

play()
