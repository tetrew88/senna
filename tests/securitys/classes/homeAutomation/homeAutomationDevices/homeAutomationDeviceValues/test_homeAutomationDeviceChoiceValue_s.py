"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceChoiceValue import *

class Test_homeAutomationDeviceChoiceValue_s(unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceChoiceValue

            test list:
                a falsified data can not ask a value out of the choices
                the names of the choices can not write a false line in a log
    """

    def setUp(self):
        self.choices = [{"value": 0, "name": "off"}, {"value": 1, "name": "comfort"}, {"value": 11, "name": "economy"}]
        self.instance = HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey="mode", homeAutomationDeviceValueConfirmed=1, homeAutomationDeviceValueRequested=11, homeAutomationDeviceValueChoices=self.choices, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_security_falsified_data(self):
        data = self.instance.to_dict()

        for badData in ({"homeAutomationDeviceValueRequested": 99}, {"homeAutomationDeviceValueChoices": []}, {"homeAutomationDeviceValueChoices": [{"value": 11, "name": "a"}, {"value": 12, "name": "a"}]}):
            assert self.instance.from_dict(data | badData) == False
            assert self.instance.to_dict() == data
            with self.assertRaises(TypeError):
                HomeAutomationDeviceChoiceValue.__init_from_dict__(data | badData)

    def test_security_name_on_several_lines(self):
        with self.assertRaises(TypeError):
            self.instance.homeAutomationDeviceValueChoices = [{"value": 0, "name": "off\nERROR false line"}]
        assert self.instance.get_choices_names() == ["off", "comfort", "economy"]
