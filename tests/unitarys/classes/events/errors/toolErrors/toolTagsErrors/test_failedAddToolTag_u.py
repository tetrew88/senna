"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedAddToolTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddToolTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddToolTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddToolTag
    target = ToolTarget()
    mothers = (ToolTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "toolTagsError",
        "event": "failed add tool tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add tool tag error",
        "classDescription": "class contained all basic information/functinality of a failed add tool tag error"
    }
