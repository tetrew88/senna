"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedChangeInterfaceState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeInterfaceState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeInterfaceState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeInterfaceState
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "interfaceStateError",
        "event": "failed change interface state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change interface state error",
        "classDescription": "class contained all basic information/functinality of a failed change interface state error"
    }
