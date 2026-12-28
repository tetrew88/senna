"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedUnlockMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockMod
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modStateError",
        "event": "failed unlock mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock mod error",
        "classDescription": "class contained all basic information/functinality of a failed unlock mod error"
    }
