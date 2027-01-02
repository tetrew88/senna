"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.childModeNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeNotFound
    target = ChildModeTarget()
    mothers = (ChildModeOperationError,)
    defaultValues = {
        "childModeAction": "search",
        "eventType": "childModeOperationError",
        "event": "child mode not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of child mode not found error",
        "classDescription": "class contained all basic information/functinality of a child mode not found error"
    }
