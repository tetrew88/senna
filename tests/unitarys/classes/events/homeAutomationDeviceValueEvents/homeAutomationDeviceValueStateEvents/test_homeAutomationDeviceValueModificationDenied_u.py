"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueModificationDenied
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "homeAutomationDeviceValueStateEvent",
        "event": "home automation device value modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of home automation device value modification denied event",
        "classDescription": "class contained all basic information/functinality of a home automation device value modification denied event"
    }
