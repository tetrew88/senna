"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.processToolErrors.processToolError import *
from classes.tools.processTools.processTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_processToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessToolError
    target = ToolTarget(ProcessTool)
    mothers = (ProcessToolEvent, ToolError)
    defaultValues = {
        "processPid": -1,
        "processAction": "",
        "eventType": "processToolError",
        "event": "process tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process tool error",
        "classDescription": "class contained all basic information/functinality of all process tool error of the core"
    }
