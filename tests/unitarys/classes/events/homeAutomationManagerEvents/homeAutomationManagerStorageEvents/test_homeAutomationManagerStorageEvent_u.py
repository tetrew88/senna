"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerStorageEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassStorageEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationManagerStorageEvent",
        "event": "home automation manager storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager storage event",
        "classDescription": "class contained all basic information/functinality of a home automation manager storage event"
    }