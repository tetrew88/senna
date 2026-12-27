"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.toolLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolLifeCycleError
    target = ToolTarget()
    mothers = (ClassLifeCycleError, ToolError)
    defaultValues = {
        "eventType": "toolLifeCycleError",
        "event": "tool life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of tool life cycle error",
        "classDescription": "class contained all basic information/functinality of all tool life cycle error of the core"
    }
