"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerOperationErrors.failedOpenHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedOpenHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedOpenHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedOpenHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerOperationError,)
    defaultValues = {
        "homeAutomationManagerAction": "open",
        "eventType": "homeAutomationManagerOperationError",
        "event": "failed open home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed open home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed open home automation manager error"
    }