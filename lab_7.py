# SWOT аналіз для проєкту DroneVision AI

class SWOTAnalysis:
    def __init__(self, strengths, weaknesses, opportunities, threats):
        self.strengths = strengths
        self.weaknesses = weaknesses
        self.opportunities = opportunities
        self.threats = threats

    def display_matrix(self):
        print("=== SWOT АНАЛІЗ: DroneVision AI ===\n")
        print("🔹 СИЛЬНІ СТОРОНИ (Strengths):")
        for s in self.strengths:
            print(f" - {s}")

        print("\n🔸 СЛАБКІ СТОРОНИ (Weaknesses):")
        for w in self.weaknesses:
            print(f" - {w}")

        print("\n🟢 МОЖЛИВОСТІ (Opportunities):")
        for o in self.opportunities:
            print(f" - {o}")

        print("\n🔴 ЗАГРОЗИ (Threats):")
        for t in self.threats:
            print(f" - {t}")

# Дані SWOT для DroneVision AI
strengths = [
    "Використання сучасних алгоритмів комп’ютерного зору",
    "Можливість роботи в реальному часі",
    "Висока точність розпізнавання об’єктів",
    "Підтримка безпілотних систем різних виробників"
]

weaknesses = [
    "Високі вимоги до обчислювальних ресурсів",
    "Залежність від стабільного підключення до мережі",
    "Потреба у великій кількості навчальних даних"
]

opportunities = [
    "Інтеграція з системами моніторингу надзвичайних ситуацій",
    "Використання в сільському господарстві, армії та логістиці",
    "Отримання грантів або інвестицій у сфері AI та дронів"
]

threats = [
    "Конкуренція з міжнародними AI-компаніями",
    "Регуляторні обмеження на використання дронів",
    "Ризики втрати даних або кібератак"
]

# Створення та відображення матриці
drone_swot = SWOTAnalysis(strengths, weaknesses, opportunities, threats)
drone_swot.display_matrix()
