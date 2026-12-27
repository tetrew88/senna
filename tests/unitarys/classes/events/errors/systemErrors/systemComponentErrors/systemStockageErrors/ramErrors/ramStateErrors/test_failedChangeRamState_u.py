"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRamState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRamState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRamState
    target = RamTarget()
    mothers = (FailedChangeSystemStockageState, RamStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "ramStateError",
        "event": "failed change ram state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change ram state error",
        "classDescription": "class contained all basic information/functinality of a failed change ram state error"
    }
