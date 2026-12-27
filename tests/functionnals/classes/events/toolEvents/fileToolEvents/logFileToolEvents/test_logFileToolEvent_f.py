"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.logFileToolEvent import *
from classes.tools.fileTools.logFileTools.logFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileToolEvent
    target = ToolTarget(LogFileTool)
