"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeError
    target = ChildModeTarget()
    mothers = (ChildModeEvent, ClassError)
    defaultValues = {
        "eventType": "childModeError",
        "event": "child mode error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode error",
        "classDescription": "class contained all basic information/functinality of all child mode error of the core"
    }
