"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeUnlockedError
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "childModeStateError",
        "event": "child mode unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of child mode unlocked error",
        "classDescription": "class contained all basic information/functinality of a child mode unlocked error"
    }
