"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedLockElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateError",
        "event": "failed lock element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock element manager error",
        "classDescription": "class contained all basic information/functinality of a failed lock element manager error"
    }