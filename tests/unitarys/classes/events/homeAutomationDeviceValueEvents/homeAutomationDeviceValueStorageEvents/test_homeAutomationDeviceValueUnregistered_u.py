"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueUnregistered
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationDeviceValueStorageEvent",
        "event": "home automation device value unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value unregistered event",
        "classDescription": "class contained all basic information/functinality of a home automation device value unregistered event"
    }
