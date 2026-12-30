"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import *
from classes.registries.classRegistry import ClassRegistry

class EvenValue(HomeAutomationDeviceValue):
    """
        example of mod: a value which only accepts even numbers
    """
    @staticmethod
    def check_value_type_conformity(value):
        return HomeAutomationDeviceValue.check_value_type_conformity(value) and type(value) is int and value % 2 == 0


class Test_homeAutomationDeviceValue_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValue

            test scenarios:
                1. The user changes the sound of a siren, the siren answers later
                2. A request survives to a restart of the program
                3. A value which is not readable is sent, then forgotten
                4. A mod adds its own rule, the registry builds the value again with its class
    """

    def setUp(self):
        self.sound = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="sound", homeAutomationDeviceValueConfirmed=1, homeAutomationDeviceValueChoices=[{"value": 1, "name": "bell"}, {"value": 2, "name": "alarm"}], homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_functional_request_of_the_user(self):
        assert self.sound.request_value(2) == True

        # as long as the siren has not answered, its sound is still the old one
        assert self.sound.get_choice_name(self.sound.homeAutomationDeviceValueConfirmed) == "bell"
        assert self.sound.is_waiting() == True

        assert self.sound.confirm_value(2) == True
        assert self.sound.get_choice_name(self.sound.homeAutomationDeviceValueConfirmed) == "alarm"
        assert self.sound.is_waiting() == False

    def test_functional_restart(self):
        self.sound.request_value(2)
        loaded = HomeAutomationDeviceValue.__init_from_json__(self.sound.to_json())

        assert loaded == self.sound
        assert (loaded.homeAutomationDeviceValueConfirmed, loaded.homeAutomationDeviceValueRequested) == (1, 2)
        assert loaded.confirm_value(2) == True
        assert loaded.is_waiting() == False

    def test_functional_value_not_readable(self):
        reset = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="reset", homeAutomationDeviceValueIsReadable=False, homeAutomationDeviceValueIsWritable=True, readOnly=False)
        reset.request_value(True)

        # the protocol sends the value: the device will never confirm it
        assert reset.cancel_request() == True
        assert (reset.is_waiting(), reset.homeAutomationDeviceValueConfirmed) == (False, None)

    def test_functional_value_of_a_mod(self):
        registry = ClassRegistry(readOnly=False)
        assert registry.register_class(EvenValue) == True
        value = EvenValue(homeAutomationDeviceValueKey="step", homeAutomationDeviceValueIsWritable=True, readOnly=False)

        assert value.request_value(3) == False
        assert value.request_value(4) == True

        rebuilt = registry.create_instance_from_dict(value.to_dict(), registry.get_class_name(value), HomeAutomationDeviceValue)
        assert type(rebuilt) is EvenValue
        assert rebuilt == value
