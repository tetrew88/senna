"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedDisableRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableRam
    target = RamTarget()
    mothers = (FailedDisableSystemStockage, RamStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "ramStateError",
        "event": "failed disable ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable ram error",
        "classDescription": "class contained all basic information/functinality of a failed disable ram error"
    }
