"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import *
from tests.commons.commonClassTests_u import *

class Test_homeAutomationDeviceBooleanValue_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceBooleanValue

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                only a bool is accepted
                is_on
                request methods
                request_toggle
    """

    coreClass = HomeAutomationDeviceBooleanValue

    def setUp(self):
        self.instance = HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="switch", homeAutomationDeviceValueConfirmed=False, homeAutomationDeviceValueRequested=True, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.instance, HomeAutomationDeviceValue)
        assert self.instance.classType == "HomeAutomationDeviceBooleanValue"
        assert self.instance.isConform == True

    def test_creation(self):
        assert (self.instance.homeAutomationDeviceValueConfirmed, self.instance.homeAutomationDeviceValueRequested) == (False, True)
        value = HomeAutomationDeviceBooleanValue()
        assert (value.homeAutomationDeviceValueConfirmed, value.homeAutomationDeviceValueRequested, value.readOnly) == (None, None, True)

        for name in ("homeAutomationDeviceValueConfirmed", "homeAutomationDeviceValueRequested"):
            with self.assertRaises(TypeError):
                HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueIsWritable=True, **{name: 1})

    def test_only_a_bool_is_accepted(self):
        for value in (True, False):
            assert HomeAutomationDeviceBooleanValue.check_value_type_conformity(value) == True
        for value in (0, 1, "True", None):
            assert HomeAutomationDeviceBooleanValue.check_value_type_conformity(value) == False
            assert self.instance.request_value(value) == False
            assert self.instance.confirm_value(value) == False

    def test_is_on(self):
        assert HomeAutomationDeviceBooleanValue().is_on() == False
        assert self.instance.is_on() == False
        self.instance.confirm_value(True)
        assert self.instance.is_on() == True

    def test_request_methods(self):
        assert self.instance.request_off() == True
        assert self.instance.homeAutomationDeviceValueRequested == False
        # False is a request: it is not "nothing is asked"
        assert self.instance.is_waiting() == True
        assert self.instance.request_on() == True
        assert self.instance.homeAutomationDeviceValueRequested == True

        self.instance.lock()
        assert (self.instance.request_on(), self.instance.request_off(), self.instance.request_toggle()) == (False, False, False)

    def test_request_toggle(self):
        # opposite of the value asked, then of the value of the device
        assert self.instance.request_toggle() == True
        assert self.instance.homeAutomationDeviceValueRequested == False
        self.instance.confirm_value(False)
        assert self.instance.request_toggle() == True
        assert self.instance.homeAutomationDeviceValueRequested == True

        # unknown value
        assert HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueIsWritable=True, readOnly=False).request_toggle() == False
