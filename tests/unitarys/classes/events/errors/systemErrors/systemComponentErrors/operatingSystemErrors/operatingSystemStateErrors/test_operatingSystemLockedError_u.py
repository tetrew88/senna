"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemLockedError
    target = OperatingSystemTarget()
    mothers = (SystemComponentLockedError, OperatingSystemStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "operatingSystemStateError",
        "event": "operating system locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of operating system locked error",
        "classDescription": "class contained all basic information/functinality of an operating system locked error"
    }
