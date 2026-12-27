"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.jsonLogFileToolEvents.jsonLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileToolEvent
    target = ToolTarget(JsonLogFileTool)
