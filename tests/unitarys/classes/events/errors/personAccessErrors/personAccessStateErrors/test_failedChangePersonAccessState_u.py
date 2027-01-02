"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedChangePersonAccessState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonAccessState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonAccessState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonAccessState
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAccessStateError",
        "event": "failed change person access state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person access state error",
        "classDescription": "class contained all basic information/functinality of a failed change person access state error"
    }
