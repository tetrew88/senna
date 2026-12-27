"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolNotConform
    target = ToolTarget()
    mothers = (ClassNotConform, ToolError)
    defaultValues = {
        "eventType": "toolError",
        "event": "tool not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of tool not conform error",
        "classDescription": "class contained all basic information/functinality of a tool not conform error"
    }
