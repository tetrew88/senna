"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.bytesLogFileToolEvents.bytesLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileToolEvent
    target = ToolTarget(BytesLogFileTool)
