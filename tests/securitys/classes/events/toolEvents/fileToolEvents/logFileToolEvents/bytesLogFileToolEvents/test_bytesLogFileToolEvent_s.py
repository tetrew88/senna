"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.bytesLogFileToolEvents.bytesLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileToolEvent
    target = ToolTarget(BytesLogFileTool)
