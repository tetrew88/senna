"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueConfirmed import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueConfirmed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueConfirmed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueConfirmed
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "confirm",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationEvent",
        "event": "home automation device value confirmed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value confirmed event",
        "classDescription": "class contained all basic information/functinality of a home automation device value confirmed event"
    }
