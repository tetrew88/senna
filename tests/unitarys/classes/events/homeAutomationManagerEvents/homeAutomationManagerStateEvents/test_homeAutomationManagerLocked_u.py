"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerLocked
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager locked event",
        "classDescription": "class contained all basic information/functinality of a home automation manager locked event"
    }