"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedLockRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockRam
    target = RamTarget()
    mothers = (FailedLockSystemStockage, RamStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateError",
        "event": "failed lock ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock ram error",
        "classDescription": "class contained all basic information/functinality of a failed lock ram error"
    }
