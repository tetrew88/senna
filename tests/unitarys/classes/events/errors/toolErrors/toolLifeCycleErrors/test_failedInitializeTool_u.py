"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedInitializeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeTool
    target = ToolTarget()
    mothers = (ToolLifeCycleError,)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "failed initialize tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize tool error",
        "classDescription": "class contained all basic information/functinality of a failed initialize tool error"
    }
