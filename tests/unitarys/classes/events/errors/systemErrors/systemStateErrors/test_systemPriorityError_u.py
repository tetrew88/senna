"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemPriorityError
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "systemStateError",
        "event": "system priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system priority error",
        "classDescription": "class contained all basic information/functinality of a system priority error"
    }
