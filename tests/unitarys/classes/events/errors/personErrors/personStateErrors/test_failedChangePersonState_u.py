"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedChangePersonState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonState
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personStateError",
        "event": "failed change person state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person state error",
        "classDescription": "class contained all basic information/functinality of a failed change person state error"
    }
