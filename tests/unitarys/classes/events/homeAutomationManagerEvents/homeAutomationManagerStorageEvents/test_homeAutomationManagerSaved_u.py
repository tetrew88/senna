"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerSaved
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "homeAutomationManagerStorageEvent",
        "event": "home automation manager saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager saved event",
        "classDescription": "class contained all basic information/functinality of a home automation manager saved event"
    }