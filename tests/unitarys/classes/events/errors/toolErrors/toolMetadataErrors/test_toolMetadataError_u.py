"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.toolMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolMetadataError
    target = ToolTarget()
    mothers = (ClassMetadataError, ToolError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "toolMetadataError",
        "event": "tool metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of tool metadata error",
        "classDescription": "class contained all basic information/functinality of all tool metadata error of the core"
    }
