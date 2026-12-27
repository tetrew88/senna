"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolSerializationErrors.failedDeserializeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeTool
    target = ToolTarget()
    mothers = (ToolSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "toolSerializationError",
        "event": "failed deserialize tool",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize tool error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize tool error"
    }
