"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedUnlockBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockBus
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "busStateError",
        "event": "failed unlock bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock bus error",
        "classDescription": "class contained all basic information/functinality of a failed unlock bus error"
    }
