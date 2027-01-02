"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedUpdateChildModeTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateChildModeTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateChildModeTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateChildModeTags
    target = ChildModeTarget()
    mothers = (ChildModeTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "childModeTagsError",
        "event": "failed update child mode tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update child mode tags error",
        "classDescription": "class contained all basic information/functinality of a failed update child mode tags error"
    }
