"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedRemoveToolTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveToolTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveToolTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveToolTag
    target = ToolTarget()
    mothers = (ToolTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "toolTagsError",
        "event": "failed remove tool tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove tool tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove tool tag error"
    }
