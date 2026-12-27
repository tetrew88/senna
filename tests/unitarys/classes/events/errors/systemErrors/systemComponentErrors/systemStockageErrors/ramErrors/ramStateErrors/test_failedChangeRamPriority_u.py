"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRamPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRamPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRamPriority
    target = RamTarget()
    mothers = (FailedChangeSystemStockagePriority, RamStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "ramStateError",
        "event": "failed change ram priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change ram priority error",
        "classDescription": "class contained all basic information/functinality of a failed change ram priority error"
    }
