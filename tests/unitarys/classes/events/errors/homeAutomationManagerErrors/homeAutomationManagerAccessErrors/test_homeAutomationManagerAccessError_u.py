"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.homeAutomationManagerAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerAccessError
    target = HomeAutomationManagerTarget()
    mothers = (ClassAccessError, HomeAutomationManagerError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationManagerAccessError",
        "event": "home automation manager access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of home automation manager access error",
        "classDescription": "class contained all basic information/functinality of all home automation manager access error of the core"
    }