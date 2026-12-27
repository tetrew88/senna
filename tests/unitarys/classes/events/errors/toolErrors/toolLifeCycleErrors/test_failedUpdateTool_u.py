"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedUpdateTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateTool
    target = ToolTarget()
    mothers = (ToolLifeCycleError,)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "failed update tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update tool error",
        "classDescription": "class contained all basic information/functinality of a failed update tool error"
    }
