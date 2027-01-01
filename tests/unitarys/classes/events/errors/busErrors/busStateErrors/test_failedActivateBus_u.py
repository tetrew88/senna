"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedActivateBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateBus
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateError",
        "event": "failed activate bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate bus error",
        "classDescription": "class contained all basic information/functinality of a failed activate bus error"
    }
