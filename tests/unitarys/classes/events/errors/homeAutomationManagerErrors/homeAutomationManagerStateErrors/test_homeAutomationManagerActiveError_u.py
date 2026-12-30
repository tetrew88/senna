"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerActiveError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationManagerStateError",
        "event": "home automation manager active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation manager active error",
        "classDescription": "class contained all basic information/functinality of a home automation manager active error"
    }