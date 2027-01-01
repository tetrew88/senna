"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.multipleChoiceInput import *
from tests.commons.commonElementTests_u import *

class Test_multipleChoiceInput_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the MultipleChoiceInput

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                choose value
                choose values
                one choice by line
                chosen choices
    """

    coreClass = MultipleChoiceInput
    values = {"chosenValues": [1, True], "choiceValue": 1, "inputChoices": [{"value": 0, "name": "Off"}, {"value": 1, "name": "On"}, {"value": True, "name": "Always"}]}
    badValues = {"chosenValues": ["a", [None], [[1]], [1, 1.0], [float("nan")]], "choiceValue": [[1]], "inputChoices": [[1]]}

    def test_choose_value(self):
        received = []
        self.instance.set_change_method(received.append)

        # 1 is left, 0 is added: always in the order of the choices
        assert [self.instance.choose_value(value) for value in [1, 0, 5, None]] == [True, True, False, False]
        assert received == [[True], [0, True]]
        assert (self.instance.chosenValues, self.instance.choiceValue) == ([0, True], 0)
        assert self.coreClass(**self.values).choose_value(0) == False

    def test_choose_values(self):
        received = []
        self.instance.set_change_method(received.append)
        assert [self.instance.receive_change(values) for values in [[0], [], [5], "a", None, [0, 0]]] == [True, True, False, False, False, False]
        assert received == [[0], []]
        assert self.instance.get_change_value() == []
        assert self.coreClass(**self.values).choose_values([0]) == False

        # a value which is not in the choices anymore is forgotten at the next touch
        self.instance.chosenValues = ["old", 0]
        self.instance.choose_value(1)
        assert self.instance.chosenValues == [0, 1]

    def test_one_choice_by_line(self):
        assert [self.instance.get_columns_count(width) for width in [1000, 10]] == [1, 1]
        assert self.instance.get_rows_count(1000, GRAPHIC_CHOICE_HEIGHT + GRAPHIC_CHOICE_SPACE) == 3
        assert [place[0] for place in self.instance.get_places(1000, 200)] == [0, 0, 0]

    def test_chosen_choices(self):
        self.get_picture(self.instance)
        assert [self.instance.get_part(f"background{number}").partColor for number in range(3)] == ["track", "accent", "accent"]
        assert self.instance.get_part("text0").partAlignment == "left"
