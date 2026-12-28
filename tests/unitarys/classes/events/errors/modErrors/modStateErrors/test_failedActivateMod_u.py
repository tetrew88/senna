"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedActivateMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateMod
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateError",
        "event": "failed activate mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate mod error",
        "classDescription": "class contained all basic information/functinality of a failed activate mod error"
    }
