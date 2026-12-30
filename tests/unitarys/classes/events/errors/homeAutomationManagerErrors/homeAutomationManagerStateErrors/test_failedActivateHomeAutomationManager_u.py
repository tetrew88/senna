"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedActivateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateError",
        "event": "failed activate home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed activate home automation manager error"
    }