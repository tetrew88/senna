"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedLockInterface import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockInterface_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockInterface

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockInterface
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateError",
        "event": "failed lock interface",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock interface error",
        "classDescription": "class contained all basic information/functinality of a failed lock interface error"
    }
