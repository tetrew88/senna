"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModePriorityError
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "childModeStateError",
        "event": "child mode priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of child mode priority error",
        "classDescription": "class contained all basic information/functinality of a child mode priority error"
    }
