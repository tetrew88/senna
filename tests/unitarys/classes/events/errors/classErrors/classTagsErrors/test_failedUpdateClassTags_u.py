"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedUpdateClassTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateClassTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateClassTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateClassTags
    target = MainClassTarget()
    mothers = (ClassTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "classTagsError",
        "event": "failed update class tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update class tags error",
        "classDescription": "class contained all basic information/functinality of a failed update class tags error"
    }
