"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedChangeBusPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBusPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBusPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBusPriority
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "busStateError",
        "event": "failed change bus priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bus priority error",
        "classDescription": "class contained all basic information/functinality of a failed change bus priority error"
    }
