"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.choiceInput import *
from tests.commons.commonElementTests_s import *

class Test_choiceInput_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the ChoiceInput

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                protected choices
    """

    coreClass = ChoiceInput
    values = {"choiceValue": 1, "inputChoices": [{"value": 0, "name": "Off"}, {"value": 1, "name": "On"}, {"value": True, "name": "Always"}]}

    def test_protected_choices(self):
        choices = [{"value": 0, "name": "Off"}]
        self.instance.inputChoices = choices
        choices[0]["name"] = ["bad"]
        self.instance.inputChoices[0]["name"] = ["bad"]
        self.instance.inputChoices.append("bad")
        assert self.instance.inputChoices == [{"value": 0, "name": "Off"}]
        assert self.instance.isConform == True
