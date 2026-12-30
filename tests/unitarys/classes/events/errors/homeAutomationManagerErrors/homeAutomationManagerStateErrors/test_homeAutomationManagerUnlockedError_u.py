"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerUnlockedError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateError",
        "event": "home automation manager unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation manager unlocked error",
        "classDescription": "class contained all basic information/functinality of a home automation manager unlocked error"
    }