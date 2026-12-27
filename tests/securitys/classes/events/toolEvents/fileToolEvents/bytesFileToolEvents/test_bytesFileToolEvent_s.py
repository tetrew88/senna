"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.bytesFileToolEvents.bytesFileToolEvent import *
from classes.tools.fileTools.bytesFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileToolEvent
    target = ToolTarget(BytesFileTool)
