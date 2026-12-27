"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemUnlockedError
    target = OperatingSystemTarget()
    mothers = (SystemComponentUnlockedError, OperatingSystemStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateError",
        "event": "operating system unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of operating system unlocked error",
        "classDescription": "class contained all basic information/functinality of an operating system unlocked error"
    }
