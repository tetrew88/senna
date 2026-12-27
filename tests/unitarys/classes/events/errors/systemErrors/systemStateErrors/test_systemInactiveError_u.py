"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemInactiveError
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStateError",
        "event": "system inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system inactive error",
        "classDescription": "class contained all basic information/functinality of a system inactive error"
    }
