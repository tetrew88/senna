"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.childModeOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeOperationError
    target = ChildModeTarget()
    mothers = (ChildModeOperationEvent, ChildModeError)
    defaultValues = {
        "childModeAction": "",
        "eventType": "childModeOperationError",
        "event": "child mode operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode operation error",
        "classDescription": "class contained all basic information/functinality of all child mode operation error of the core"
    }
