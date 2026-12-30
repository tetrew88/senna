"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueRegistered
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationDeviceValueStorageEvent",
        "event": "home automation device value registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value registered event",
        "classDescription": "class contained all basic information/functinality of a home automation device value registered event"
    }
