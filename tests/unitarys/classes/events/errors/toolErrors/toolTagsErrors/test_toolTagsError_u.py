"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.toolTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolTagsError
    target = ToolTarget()
    mothers = (ClassTagsError, ToolError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "toolTagsError",
        "event": "tool tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of tool tags error",
        "classDescription": "class contained all basic information/functinality of all tool tags error of the core"
    }
