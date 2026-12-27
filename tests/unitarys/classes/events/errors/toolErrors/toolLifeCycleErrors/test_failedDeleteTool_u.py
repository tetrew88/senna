"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedDeleteTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteTool
    target = ToolTarget()
    mothers = (ToolLifeCycleError,)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "failed delete tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete tool error",
        "classDescription": "class contained all basic information/functinality of a failed delete tool error"
    }
