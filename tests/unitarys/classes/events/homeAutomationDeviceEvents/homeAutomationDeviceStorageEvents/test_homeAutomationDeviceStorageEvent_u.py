"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceStorageEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassStorageEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationDeviceStorageEvent",
        "event": "home automation device storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device storage event",
        "classDescription": "class contained all basic information/functinality of a home automation device storage event"
    }
