"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedUnlockElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementManagerStateError",
        "event": "failed unlock element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock element manager error",
        "classDescription": "class contained all basic information/functinality of a failed unlock element manager error"
    }