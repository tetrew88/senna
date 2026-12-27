"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolAttributeNotConform
    target = ToolTarget()
    mothers = (ClassAttributeNotConform, ToolError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "toolError",
        "event": "tool attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of tool attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a tool attribute not conform error"
    }
