"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeClassState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeClassState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeClassState
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "classStateError",
        "event": "failed change class state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change class state error",
        "classDescription": "class contained all basic information/functinality of a failed change class state error"
    }
