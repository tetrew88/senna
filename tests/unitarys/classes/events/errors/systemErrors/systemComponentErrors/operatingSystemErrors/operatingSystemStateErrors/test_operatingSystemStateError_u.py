"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemStateError
    target = OperatingSystemTarget()
    mothers = (SystemComponentStateError, OperatingSystemError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "operatingSystemStateError",
        "event": "operating system state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system state error",
        "classDescription": "class contained all basic information/functinality of an operating system state error"
    }
