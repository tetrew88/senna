"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedUnlockRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockRam
    target = RamTarget()
    mothers = (FailedUnlockSystemStockage, RamStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "ramStateError",
        "event": "failed unlock ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock ram error",
        "classDescription": "class contained all basic information/functinality of a failed unlock ram error"
    }
