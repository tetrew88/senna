"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceLoaded
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "homeAutomationDeviceStorageEvent",
        "event": "home automation device loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device loaded event",
        "classDescription": "class contained all basic information/functinality of a home automation device loaded event"
    }
