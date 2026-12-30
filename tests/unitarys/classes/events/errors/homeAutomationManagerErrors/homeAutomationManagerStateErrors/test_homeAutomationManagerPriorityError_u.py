"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerPriorityError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "homeAutomationManagerStateError",
        "event": "home automation manager priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation manager priority error",
        "classDescription": "class contained all basic information/functinality of a home automation manager priority error"
    }