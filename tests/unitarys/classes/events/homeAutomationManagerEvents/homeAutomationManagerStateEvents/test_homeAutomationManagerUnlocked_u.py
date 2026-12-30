"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerUnlocked
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager unlocked event",
        "classDescription": "class contained all basic information/functinality of a home automation manager unlocked event"
    }