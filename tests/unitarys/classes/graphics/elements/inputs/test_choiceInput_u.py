"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.choiceInput import *
from tests.commons.commonElementTests_u import *

class Test_choiceInput_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the ChoiceInput

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                compare values
                choose value
                get rows count
                get places
                chosen choice
    """

    coreClass = ChoiceInput
    values = {"choiceValue": 1, "inputChoices": [{"value": 0, "name": "Off"}, {"value": 1, "name": "On"}, {"value": True, "name": "Always"}]}
    badValues = {"choiceValue": [[1], {}, float("nan")], "inputChoices": ["Off", [1], [{"value": 0}], [{"value": None, "name": "Off"}], [{"value": 0, "name": 1}], [{"value": 0, "name": "a"}, {"value": 0.0, "name": "b"}], [{"value": number, "name": ""} for number in range(GRAPHIC_CHOICE_MAX_COUNT + 1)]]}

    def test_compare_values(self):
        assert ChoiceInput.compare_values(20, 20.0) == True
        assert ChoiceInput.compare_values("a", "a") == True
        assert ChoiceInput.compare_values(True, 1) == False
        assert ChoiceInput.compare_values(None, 0) == False

    def test_choose_value(self):
        received = []
        self.instance.set_change_method(received.append)
        assert self.instance.receive_change(0) == True
        assert (self.instance.choiceValue, self.instance.get_change_value()) == (0, 0)
        assert self.instance.choose_value(True) == True
        assert received == [0, True]

        for value in [5, None, "Off", [0]]:
            assert self.instance.choose_value(value) == False

        assert self.coreClass(inputChoices=self.values["inputChoices"]).choose_value(0) == False

        # the program changes the value: its method is not called
        self.instance.choiceValue = None
        assert received == [0, True]

    def test_get_rows_count(self):
        # three choices: on one line, then one under the other
        assert [self.instance.get_columns_count(width) for width in [1000, 300, 10]] == [3, 2, 1]
        assert self.instance.get_rows_count(1000, GRAPHIC_CHOICE_HEIGHT) == 1
        assert self.instance.get_rows_count(10, GRAPHIC_CHOICE_HEIGHT + GRAPHIC_CHOICE_SPACE) == 3
        assert self.instance.get_rows_count(10, 0) == 1
        self.instance.inputChoices = []
        assert self.instance.get_needed_height(100) == 0
        assert self.instance.get_places(100, 100) == []

    def test_get_places(self):
        # nothing goes out of the element, also in a small one
        for width, height in [(600, 40), (300, 100), (100, 300), (30, 30), (1, 1)]:
            places = self.instance.get_places(width, height)
            assert len(places) == 3
            assert self.get_picture(self.instance, width, height) is not None

            for left, top, placeWidth, placeHeight in places:
                assert left >= 0 and top >= 0 and placeWidth > 0 and placeHeight > 0
                assert left + placeWidth <= width + 0.01 and top + placeHeight <= height + 0.01

    def test_chosen_choice(self):
        self.get_picture(self.instance)
        # 1 is not True: only one choice has the main color
        assert [self.instance.get_part(f"background{number}").partColor for number in range(3)] == ["track", "accent", "track"]
        assert self.instance.get_part("text1").partColor == "accentText"

        # new choices: new parts
        self.instance.inputChoices = [{"value": "a", "name": "A"}]
        self.get_picture(self.instance)
        assert self.instance.get_part("text0").partText == "A"
        assert self.instance.get_part("text1") is None
