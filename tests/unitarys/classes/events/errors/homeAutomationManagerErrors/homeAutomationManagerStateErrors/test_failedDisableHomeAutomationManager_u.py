"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedDisableHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationManagerStateError",
        "event": "failed disable home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed disable home automation manager error"
    }