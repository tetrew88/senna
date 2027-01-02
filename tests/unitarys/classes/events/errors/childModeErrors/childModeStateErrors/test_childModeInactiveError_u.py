"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeInactiveError
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "childModeStateError",
        "event": "child mode inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of child mode inactive error",
        "classDescription": "class contained all basic information/functinality of a child mode inactive error"
    }
