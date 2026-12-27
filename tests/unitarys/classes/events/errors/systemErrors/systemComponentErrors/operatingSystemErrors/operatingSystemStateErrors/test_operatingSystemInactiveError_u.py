"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemInactiveError
    target = OperatingSystemTarget()
    mothers = (SystemComponentInactiveError, OperatingSystemStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "operatingSystemStateError",
        "event": "operating system inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of operating system inactive error",
        "classDescription": "class contained all basic information/functinality of an operating system inactive error"
    }
