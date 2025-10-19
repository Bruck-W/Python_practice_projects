import random
import copy

class Hat:
    def __init__(self, **kwargs):
        self.contents = []
        for color, count in kwargs.items():
            self.contents.extend([color] * count)

    def draw(self, num):
        if num >= len(self.contents):
            drawn = self.contents.copy()
            self.contents.clear()
            return drawn
        else:
            drawn = random.sample(self.contents, num)
            for ball in drawn:
                self.contents.remove(ball)
            return drawn

def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    success_count = 0

    for _ in range(num_experiments):
        hat_copy = copy.deepcopy(hat)
        drawn_balls = hat_copy.draw(num_balls_drawn)

        # Count the drawn balls
        drawn_counts = {}
        for ball in drawn_balls:
            drawn_counts[ball] = drawn_counts.get(ball, 0) + 1

        # Check if all expected balls are present in required quantities
        success = True
        for color, count in expected_balls.items():
            if drawn_counts.get(color, 0) < count:
                success = False
                break

        if success:
            success_count += 1

    return success_count / num_experiments

# Example usage (uncomment to run test)
# hat = Hat(blue=5, red=4, green=2)
# probability = experiment(hat=hat, expected_balls={"red": 1, "green": 2}, num_balls_drawn=4, num_experiments=2000)
# print("Estimated Probability:", probability)