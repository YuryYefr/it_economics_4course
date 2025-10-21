# Клас для оцінки Use Case Points
class UseCasePoints:
    def __init__(self):
        # Вагові коефіцієнти для акторів
        self.actor_weights = {"simple": 1, "average": 2, "complex": 3}
        # Вагові коефіцієнти для випадків використання
        self.usecase_weights = {"simple": 5, "average": 10, "complex": 15}
        # Технічні фактори (0-5)
        self.technical_factors = {
            "T1": 0, "T2": 0, "T3": 0, "T4": 0, "T5": 0,
            "T6": 0, "T7": 0, "T8": 0, "T9": 0, "T10": 0,
            "T11": 0, "T12": 0, "T13": 0
        }
        # Фактори навколишнього середовища (0-5)
        self.environment_factors = {
            "E1": 0, "E2": 0, "E3": 0, "E4": 0, "E5": 0,
            "E6": 0, "E7": 0, "E8": 0
        }

    def calculate_UAW(self, actors):
        # actors = {"simple": n1, "average": n2, "complex": n3}
        UAW = sum(actors[level] * self.actor_weights[level] for level in actors)
        return UAW

    def calculate_UUCW(self, usecases):
        # usecases = {"simple": n1, "average": n2, "complex": n3}
        UUCW = sum(usecases[level] * self.usecase_weights[level] for level in usecases)
        return UUCW

    def calculate_UUCP(self, actors, usecases):
        UAW = self.calculate_UAW(actors)
        UUCW = self.calculate_UUCW(usecases)
        UUCP = UAW + UUCW
        return UUCP

    def calculate_TCF(self):
        # Technical Complexity Factor
        TCF = 0.6 + 0.01 * sum(self.technical_factors.values())
        return TCF

    def calculate_ECF(self):
        # Environmental Complexity Factor
        ECF = 1.4 + (-0.03 * sum(self.environment_factors.values()))
        return ECF

    def calculate_UCP(self, actors, usecases):
        UUCP = self.calculate_UUCP(actors, usecases)
        TCF = self.calculate_TCF()
        ECF = self.calculate_ECF()
        UCP = UUCP * TCF * ECF
        return UCP


# Використовуємо твій клас
actors = {"simple": 2, "average": 1, "complex": 1}
usecases = {"simple": 3, "average": 2, "complex": 1}

ucp_calc = UseCasePoints()

# Налаштовуємо технічні фактори
ucp_calc.technical_factors["T1"] = 3
ucp_calc.technical_factors["T2"] = 2

# Налаштовуємо фактори навколишнього середовища
ucp_calc.environment_factors["E1"] = 2
ucp_calc.environment_factors["E2"] = 1

UCP_value = ucp_calc.calculate_UCP(actors, usecases)
print(f"Use Case Points (UCP) проекту: {UCP_value:.2f}")

