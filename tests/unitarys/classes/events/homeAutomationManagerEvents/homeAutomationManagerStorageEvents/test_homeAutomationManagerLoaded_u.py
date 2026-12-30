"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerLoaded
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "homeAutomationManagerStorageEvent",
        "event": "home automation manager loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager loaded event",
        "classDescription": "class contained all basic information/functinality of a home automation manager loaded event"
    }