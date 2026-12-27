"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.failedSerializeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeTool
    target = ToolTarget()
    mothers = (ToolSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "toolSerializationError",
        "event": "failed serialize tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize tool error",
        "classDescription": "class contained all basic information/functinality of a failed serialize tool error"
    }
