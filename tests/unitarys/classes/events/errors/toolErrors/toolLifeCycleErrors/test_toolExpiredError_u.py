"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.toolExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolExpiredError
    target = ToolTarget()
    mothers = (ToolLifeCycleError,)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "tool expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of tool expired error",
        "classDescription": "class contained all basic information/functinality of a tool expired error"
    }
