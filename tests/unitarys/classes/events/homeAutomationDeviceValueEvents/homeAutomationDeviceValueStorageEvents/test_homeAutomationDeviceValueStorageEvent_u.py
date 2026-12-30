"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueStorageEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassStorageEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationDeviceValueStorageEvent",
        "event": "home automation device value storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value storage event",
        "classDescription": "class contained all basic information/functinality of a home automation device value storage event"
    }
