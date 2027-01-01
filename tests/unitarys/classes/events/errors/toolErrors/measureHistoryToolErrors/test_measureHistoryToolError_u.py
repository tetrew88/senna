"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.measureHistoryToolErrors.measureHistoryToolError import *
from classes.tools.measureHistoryTools.measureHistoryTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryToolError
    target = ToolTarget(MeasureHistoryTool)
    mothers = (MeasureHistoryToolEvent, ToolError)
    defaultValues = {
        "measureHistoryValue": "",
        "measureHistoryOperation": "",
        "eventType": "measureHistoryToolError",
        "event": "measure history tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history tool error",
        "classDescription": "class contained all basic information/functinality of all measure history tool error of the core"
    }
