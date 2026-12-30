"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerOperationErrors.homeAutomationManagerOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerOperationError
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerOperationEvent, HomeAutomationManagerError)
    defaultValues = {
        "homeAutomationManagerAction": "",
        "eventType": "homeAutomationManagerOperationError",
        "event": "home automation manager operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager operation error",
        "classDescription": "class contained all basic information/functinality of all home automation manager operation error of the core"
    }