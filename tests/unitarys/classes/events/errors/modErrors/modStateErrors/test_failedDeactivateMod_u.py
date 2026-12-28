"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedDeactivateMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeactivateMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeactivateMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeactivateMod
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "modStateError",
        "event": "failed deactivate mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed deactivate mod error",
        "classDescription": "class contained all basic information/functinality of a failed deactivate mod error"
    }
