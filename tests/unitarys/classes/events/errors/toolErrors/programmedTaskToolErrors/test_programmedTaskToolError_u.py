"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.programmedTaskToolErrors.programmedTaskToolError import *
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskToolError
    target = ToolTarget(ProgrammedTaskTool)
    mothers = (ProgrammedTaskToolEvent, ToolError)
    defaultValues = {
        "programmedTaskValue": "",
        "programmedTaskOperation": "",
        "eventType": "programmedTaskToolError",
        "event": "programmed task tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task tool error",
        "classDescription": "class contained all basic information/functinality of all programmed task tool error of the core"
    }
