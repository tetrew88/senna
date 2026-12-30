"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueSaved
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "homeAutomationDeviceValueStorageEvent",
        "event": "home automation device value saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value saved event",
        "classDescription": "class contained all basic information/functinality of a home automation device value saved event"
    }
