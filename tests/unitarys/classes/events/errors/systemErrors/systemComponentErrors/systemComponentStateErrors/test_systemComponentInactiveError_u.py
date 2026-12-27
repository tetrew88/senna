"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentInactiveError
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateError",
        "event": "system component inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system component inactive error",
        "classDescription": "class contained all basic information/functinality of a system component inactive error"
    }
