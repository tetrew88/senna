"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.childModeTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTagsError
    target = ChildModeTarget()
    mothers = (ClassTagsError, ChildModeError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "childModeTagsError",
        "event": "child mode tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of child mode tags error",
        "classDescription": "class contained all basic information/functinality of all child mode tags error of the core"
    }
