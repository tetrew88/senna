"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.processorToolEvents.processorToolEvent import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorToolEvent
    target = ToolTarget(ProcessorTool)
