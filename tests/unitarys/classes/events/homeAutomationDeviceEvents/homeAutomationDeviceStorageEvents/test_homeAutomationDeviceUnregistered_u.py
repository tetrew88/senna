"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceUnregistered
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationDeviceStorageEvent",
        "event": "home automation device unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device unregistered event",
        "classDescription": "class contained all basic information/functinality of a home automation device unregistered event"
    }
