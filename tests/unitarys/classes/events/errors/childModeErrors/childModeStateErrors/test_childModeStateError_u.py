"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeStateError
    target = ChildModeTarget()
    mothers = (ClassStateError, ChildModeError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "childModeStateError",
        "event": "child mode state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode state error",
        "classDescription": "class contained all basic information/functinality of all child mode state error of the core"
    }
