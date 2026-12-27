"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.bytesFileToolEvents.bytesFileToolEvent import *
from classes.tools.fileTools.bytesFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileToolEvent
    target = ToolTarget(BytesFileTool)
