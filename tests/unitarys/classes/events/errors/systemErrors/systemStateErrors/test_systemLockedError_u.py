"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemLockedError
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStateError",
        "event": "system locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of system locked error",
        "classDescription": "class contained all basic information/functinality of a system locked error"
    }
