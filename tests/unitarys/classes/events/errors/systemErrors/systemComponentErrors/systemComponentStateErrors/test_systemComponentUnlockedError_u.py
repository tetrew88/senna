"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentUnlockedError
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateError",
        "event": "system component unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system component unlocked error",
        "classDescription": "class contained all basic information/functinality of a system component unlocked error"
    }
