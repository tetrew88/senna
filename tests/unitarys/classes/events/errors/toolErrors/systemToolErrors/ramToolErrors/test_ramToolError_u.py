"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.ramToolErrors.ramToolError import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamToolError
    target = ToolTarget(RamTool)
    mothers = (RamToolEvent, ToolError)
    defaultValues = {
        "ramValue": "",
        "ramAction": "",
        "eventType": "ramToolError",
        "event": "ram tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram tool error",
        "classDescription": "class contained all basic information/functinality of all ram tool error of the core"
    }
