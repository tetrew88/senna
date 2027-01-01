"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedChangeBusState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBusState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBusState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBusState
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "busStateError",
        "event": "failed change bus state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bus state error",
        "classDescription": "class contained all basic information/functinality of a failed change bus state error"
    }
