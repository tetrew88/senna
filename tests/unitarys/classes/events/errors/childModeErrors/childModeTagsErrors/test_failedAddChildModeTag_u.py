"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedAddChildModeTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddChildModeTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddChildModeTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddChildModeTag
    target = ChildModeTarget()
    mothers = (ChildModeTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "childModeTagsError",
        "event": "failed add child mode tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add child mode tag error",
        "classDescription": "class contained all basic information/functinality of a failed add child mode tag error"
    }
