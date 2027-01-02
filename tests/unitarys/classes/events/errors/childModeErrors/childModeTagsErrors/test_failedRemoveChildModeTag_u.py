"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedRemoveChildModeTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveChildModeTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveChildModeTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveChildModeTag
    target = ChildModeTarget()
    mothers = (ChildModeTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "childModeTagsError",
        "event": "failed remove child mode tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove child mode tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove child mode tag error"
    }
