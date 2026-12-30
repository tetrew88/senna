"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerStateError
    target = HomeAutomationManagerTarget()
    mothers = (ClassStateError, HomeAutomationManagerError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationManagerStateError",
        "event": "home automation manager state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager state error",
        "classDescription": "class contained all basic information/functinality of all home automation manager state error of the core"
    }