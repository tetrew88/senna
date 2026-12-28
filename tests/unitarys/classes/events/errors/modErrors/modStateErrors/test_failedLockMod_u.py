"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedLockMod import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockMod_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockMod

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockMod
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateError",
        "event": "failed lock mod",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock mod error",
        "classDescription": "class contained all basic information/functinality of a failed lock mod error"
    }
