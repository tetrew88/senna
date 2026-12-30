"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceSaved
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "homeAutomationDeviceStorageEvent",
        "event": "home automation device saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device saved event",
        "classDescription": "class contained all basic information/functinality of a home automation device saved event"
    }
