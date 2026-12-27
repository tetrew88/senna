"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.timeToolErrors.timeToolError import *
from classes.tools.timeTools.timeTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_timeToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimeToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimeToolError
    target = ToolTarget(TimeTool)
    mothers = (TimeToolEvent, ToolError)
    defaultValues = {
        "timeValue": "",
        "timeAction": "",
        "eventType": "timeToolError",
        "event": "time tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of time tool error",
        "classDescription": "class contained all basic information/functinality of all time tool error of the core"
    }
