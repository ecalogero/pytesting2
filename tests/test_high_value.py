import pytest
from lib.high_value import *

class TestHighValue():
    def test_get_highest(self):
      high_value = HighValue(3, 11)
      assert high_value.get_highest() == "Second value is higher"

      high_value = HighValue(20, 4)
      assert high_value.get_highest() == "First value is higher"

    def test_get_highest_values_are_equal(self):
      high_value = HighValue(20, 20)
      assert high_value.get_highest() == "Values are equal"

    def test_add(self):
      high_value = HighValue(5, 8)
      high_value.add(3, 'first')
      high_value.add(2, 'second')
      assert high_value.value_first == 8
      assert high_value.value_second == 10

    def test_get_highest_with_mismatched_types_raises_error(self):
      high_value = HighValue('1', 10)
      with pytest.raises(TypeError):
        high_value.get_highest()