"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequestCancelled import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueRequestCancelled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueRequestCancelled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueRequestCancelled
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "cancelRequest",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationEvent",
        "event": "home automation device value request cancelled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value request cancelled event",
        "classDescription": "class contained all basic information/functinality of a home automation device value request cancelled event"
    }
