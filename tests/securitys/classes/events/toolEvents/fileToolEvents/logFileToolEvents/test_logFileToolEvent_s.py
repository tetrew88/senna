"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.logFileToolEvent import *
from classes.tools.fileTools.logFileTools.logFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileToolEvent
    target = ToolTarget(LogFileTool)
