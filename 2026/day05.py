import math
import re


INPUT = "[0->9] [bksp] [1->9] [/2] [oct] [3] [2] [*9] [*5]"
TEST_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"
MAX_PRESSES = 3
DISPLAY_SIZE = 4


class MicrowaveThis:
  """
  Is it a good idea to microwave this?
  """
  def __init__(self, input_string):
    self.max_presses = MAX_PRESSES
    self.buttons = re.findall(r"\[([^\]]+)\]", input_string)
    self.times = {0: []}

  def _press(self, button, number):
    match button:
      case "bksp":
        return math.floor(number / 10)
      case "oct":
        return int(oct(number)[2:])
      case s if "->" in s:
        return int(str(number).replace(button[0], button[-1]))
      case s if s.startswith("*"):
        return number * int(button[-1])
      case s if s.startswith("/"):
        return number // int(button[-1])
      case s:
        return number * 10 + int(s)

  def reset(self):
    self.times = {0: []}

  def _run_round(self):
    round = {}
    for number, presses in self.times.items():
      for button in self.buttons:
        seen = self._press(button, number)
        if seen not in self.times and len(str(seen)) <= DISPLAY_SIZE:
          round[seen] = presses + [button]
    self.times = round | self.times
    return len(round)

  def run(self):
    for _ in range(self.max_presses):
      self._run_round()

  def run_part_2(self):
    results = 1
    while results > 0:
      results = self._run_round()

  def print_times(self):
    for time in sorted(self.times.keys()):
      presses = self.times[time]
      str = f"{time}: "
      for press in presses:
        str += f"[{press}]"
      print(str)

  def get_times_sum(self):
    return sum(self.times.keys())


if __name__ == "__main__":
  test = MicrowaveThis(TEST_INPUT)
  print(test.buttons)
  test.run()
  test.print_times()
  print(f"Test sum: {test.get_times_sum()}")
  microwave = MicrowaveThis(INPUT)
  microwave.run()
  print(f"Input sum: {microwave.get_times_sum()}")
  microwave.reset()
  microwave.run_part_2()
  print(f"Max Input sum: {microwave.get_times_sum()}")