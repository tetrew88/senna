"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedCreateTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateTool
    target = ToolTarget()
    mothers = (ToolLifeCycleError,)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "failed create tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create tool error",
        "classDescription": "class contained all basic information/functinality of a failed create tool error"
    }
