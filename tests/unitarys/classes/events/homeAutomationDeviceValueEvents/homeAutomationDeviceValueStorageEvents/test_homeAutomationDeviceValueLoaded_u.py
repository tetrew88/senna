"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueLoaded
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "homeAutomationDeviceValueStorageEvent",
        "event": "home automation device value loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value loaded event",
        "classDescription": "class contained all basic information/functinality of a home automation device value loaded event"
    }
