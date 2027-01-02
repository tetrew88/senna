"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeActiveError
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "childModeStateError",
        "event": "child mode active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of child mode active error",
        "classDescription": "class contained all basic information/functinality of a child mode active error"
    }
