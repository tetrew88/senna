"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedUnlockInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockInterface
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "interfaceStateError",
        "event": "failed unlock interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock interface error",
        "classDescription": "class contained all basic information/functinality of a failed unlock interface error"
    }
