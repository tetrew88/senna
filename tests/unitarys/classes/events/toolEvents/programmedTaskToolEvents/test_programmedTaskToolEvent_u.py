"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.programmedTaskToolEvents.programmedTaskToolEvent import *
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskToolEvent
    target = ToolTarget(ProgrammedTaskTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "programmedTaskValue": "",
        "programmedTaskOperation": "",
        "eventType": "programmedTaskToolEvent",
        "event": "programmed task tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task tool event",
        "classDescription": "class contained all basic information/functinality of all programmed task tool event of the core"
    }
