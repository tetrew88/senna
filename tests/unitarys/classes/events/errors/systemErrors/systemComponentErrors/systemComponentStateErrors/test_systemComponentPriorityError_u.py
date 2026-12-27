"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentPriorityError
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "systemComponentStateError",
        "event": "system component priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system component priority error",
        "classDescription": "class contained all basic information/functinality of a system component priority error"
    }
