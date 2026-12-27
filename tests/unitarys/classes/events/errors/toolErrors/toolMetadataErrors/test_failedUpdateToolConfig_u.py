"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolConfig import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateToolConfig_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateToolConfig

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateToolConfig
    target = ToolTarget()
    mothers = (ToolMetadataError,)
    defaultValues = {
        "metadataField": "toolConfig",
        "modifiedKeys": [],
        "eventType": "toolMetadataError",
        "event": "failed update tool config",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update tool config error",
        "classDescription": "class contained all basic information/functinality of a failed update tool config error"
    }
