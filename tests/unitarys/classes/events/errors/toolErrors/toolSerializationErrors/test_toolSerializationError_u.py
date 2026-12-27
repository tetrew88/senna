"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.toolSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolSerializationError
    target = ToolTarget()
    mothers = (ClassSerializationError, ToolError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "toolSerializationError",
        "event": "tool serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of tool serialization error",
        "classDescription": "class contained all basic information/functinality of all tool serialization error of the core"
    }
