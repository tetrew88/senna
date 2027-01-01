"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedLockBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockBus
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateError",
        "event": "failed lock bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock bus error",
        "classDescription": "class contained all basic information/functinality of a failed lock bus error"
    }
