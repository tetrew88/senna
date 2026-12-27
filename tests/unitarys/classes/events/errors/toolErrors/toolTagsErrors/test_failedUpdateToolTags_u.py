"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedUpdateToolTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateToolTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateToolTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateToolTags
    target = ToolTarget()
    mothers = (ToolTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "toolTagsError",
        "event": "failed update tool tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update tool tags error",
        "classDescription": "class contained all basic information/functinality of a failed update tool tags error"
    }
