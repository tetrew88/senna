"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedActivateSystem import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSystem_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSystem

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSystem
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStateError",
        "event": "failed activate system",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate system error",
        "classDescription": "class contained all basic information/functinality of a failed activate system error"
    }
