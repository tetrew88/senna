"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceClosed import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceClosed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceClosed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceClosed
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "close",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device closed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device closed event",
        "classDescription": "class contained all basic information/functinality of a home automation device closed event"
    }
