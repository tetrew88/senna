"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeReadOnlyError
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "childModeStateError",
        "event": "child mode read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of child mode read only error",
        "classDescription": "class contained all basic information/functinality of a child mode read only error"
    }
