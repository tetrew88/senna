"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemActiveError
    target = OperatingSystemTarget()
    mothers = (SystemComponentActiveError, OperatingSystemStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "operatingSystemStateError",
        "event": "operating system active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of operating system active error",
        "classDescription": "class contained all basic information/functinality of an operating system active error"
    }
