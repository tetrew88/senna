"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedActivateRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateRam
    target = RamTarget()
    mothers = (FailedActivateSystemStockage, RamStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateError",
        "event": "failed activate ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate ram error",
        "classDescription": "class contained all basic information/functinality of a failed activate ram error"
    }
