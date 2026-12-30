"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerLockedError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationManagerStateError",
        "event": "home automation manager locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of home automation manager locked error",
        "classDescription": "class contained all basic information/functinality of a home automation manager locked error"
    }