"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceRegistered
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationDeviceStorageEvent",
        "event": "home automation device registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device registered event",
        "classDescription": "class contained all basic information/functinality of a home automation device registered event"
    }
