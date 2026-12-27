"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.failedCloneTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneTool
    target = ToolTarget()
    mothers = (ToolLifeCycleError,)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "failed clone tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone tool error",
        "classDescription": "class contained all basic information/functinality of a failed clone tool error"
    }
