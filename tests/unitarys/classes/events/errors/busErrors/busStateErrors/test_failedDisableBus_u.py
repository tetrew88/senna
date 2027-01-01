"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedDisableBus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableBus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableBus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableBus
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "busStateError",
        "event": "failed disable bus",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable bus error",
        "classDescription": "class contained all basic information/functinality of a failed disable bus error"
    }
