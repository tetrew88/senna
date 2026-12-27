"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemPriorityError
    target = OperatingSystemTarget()
    mothers = (SystemComponentPriorityError, OperatingSystemStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "operatingSystemStateError",
        "event": "operating system priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of operating system priority error",
        "classDescription": "class contained all basic information/functinality of an operating system priority error"
    }
