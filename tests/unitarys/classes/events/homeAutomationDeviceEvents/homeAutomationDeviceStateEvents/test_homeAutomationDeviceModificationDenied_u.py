"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceModificationDenied
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "homeAutomationDeviceStateEvent",
        "event": "home automation device modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of home automation device modification denied event",
        "classDescription": "class contained all basic information/functinality of a home automation device modification denied event"
    }
