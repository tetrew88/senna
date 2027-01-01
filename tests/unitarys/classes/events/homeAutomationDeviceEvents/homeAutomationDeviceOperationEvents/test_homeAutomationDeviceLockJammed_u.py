"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceLockJammed import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceLockJammed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceLockJammed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceLockJammed
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceOperationEvent,)
    defaultValues = {
        "homeAutomationDeviceAction": "jamLock",
        "homeAutomationDeviceValueKey": "",
        "eventType": "homeAutomationDeviceOperationEvent",
        "event": "home automation device lock jammed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device lock jammed event",
        "classDescription": "class contained all basic information/functinality of a home automation device lock jammed event"
    }
