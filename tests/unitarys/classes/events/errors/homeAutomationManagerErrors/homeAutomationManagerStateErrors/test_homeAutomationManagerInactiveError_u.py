"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerInactiveError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateError",
        "event": "home automation manager inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of home automation manager inactive error",
        "classDescription": "class contained all basic information/functinality of a home automation manager inactive error"
    }