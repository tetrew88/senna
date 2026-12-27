"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.processorToolEvents.processorToolEvent import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorToolEvent
    target = ToolTarget(ProcessorTool)
