"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.multipleChoiceInput import *
from tests.commons.commonElementTests_s import *

class Test_multipleChoiceInput_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the MultipleChoiceInput

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                protected values
    """

    coreClass = MultipleChoiceInput
    values = {"chosenValues": [1, True], "choiceValue": 1, "inputChoices": [{"value": 0, "name": "Off"}, {"value": 1, "name": "On"}, {"value": True, "name": "Always"}]}

    def test_protected_values(self):
        values = [0]
        self.instance.chosenValues = values
        values.append(["bad"])
        self.instance.chosenValues.append(["bad"])
        self.instance.get_change_value().append(["bad"])
        assert self.instance.chosenValues == [0]

        # the program receives a copy too
        self.instance.set_change_method(lambda received: received.append(["bad"]))
        self.instance.choose_value(1)
        assert self.instance.chosenValues == [0, 1]
        assert self.instance.isConform == True
