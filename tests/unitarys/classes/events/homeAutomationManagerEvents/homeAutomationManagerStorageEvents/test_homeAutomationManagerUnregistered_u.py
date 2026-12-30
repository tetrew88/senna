"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerUnregistered
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationManagerStorageEvent",
        "event": "home automation manager unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager unregistered event",
        "classDescription": "class contained all basic information/functinality of a home automation manager unregistered event"
    }