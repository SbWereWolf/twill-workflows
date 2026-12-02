class ComparisonPolicy:
    def apply(self, value, lower, upper):
        if lower > upper:
            raise ValueError('inverted bounds')
        return max(lower, min(value, upper))

class ClampService:
    def __init__(self, policy):
        self.policy = policy
    def calculate(self, value, lower, upper):
        return self.policy.apply(value, lower, upper)

class ClampFactory:
    def create(self):
        return ClampService(ComparisonPolicy())

def clamp(value, lower, upper):
    return ClampFactory().create().calculate(value, lower, upper)
