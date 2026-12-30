"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedChangeHomeAutomationManagerPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationManagerPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationManagerPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationManagerPriority
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "homeAutomationManagerStateError",
        "event": "failed change home automation manager priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation manager priority error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation manager priority error"
    }