"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.jsonLogFileToolEvents.jsonLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileToolEvent
    target = ToolTarget(JsonLogFileTool)
