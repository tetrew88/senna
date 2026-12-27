"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemActiveError
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStateError",
        "event": "system active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system active error",
        "classDescription": "class contained all basic information/functinality of a system active error"
    }
