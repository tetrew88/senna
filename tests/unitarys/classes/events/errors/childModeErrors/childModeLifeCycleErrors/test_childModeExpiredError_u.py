"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.childModeExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeExpiredError
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleError,)
    defaultValues = {
        "eventType": "childModeLifeCycleError",
        "event": "child mode expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of child mode expired error",
        "classDescription": "class contained all basic information/functinality of a child mode expired error"
    }
