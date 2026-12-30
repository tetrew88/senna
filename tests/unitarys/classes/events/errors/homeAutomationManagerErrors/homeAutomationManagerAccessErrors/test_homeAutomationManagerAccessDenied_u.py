"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.homeAutomationManagerAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerAccessDenied
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationManagerAccessError",
        "event": "home automation manager access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of home automation manager access denied error",
        "classDescription": "class contained all basic information/functinality of a home automation manager access denied error"
    }