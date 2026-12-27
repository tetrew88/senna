"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemComponentState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemComponentState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemComponentState
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemComponentStateError",
        "event": "failed change system component state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system component state error",
        "classDescription": "class contained all basic information/functinality of a failed change system component state error"
    }
