"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedDisableSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSystem
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStateError",
        "event": "failed disable system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable system error",
        "classDescription": "class contained all basic information/functinality of a failed disable system error"
    }
