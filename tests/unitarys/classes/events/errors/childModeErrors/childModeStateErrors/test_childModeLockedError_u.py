"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeLockedError
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "childModeStateError",
        "event": "child mode locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of child mode locked error",
        "classDescription": "class contained all basic information/functinality of a child mode locked error"
    }
