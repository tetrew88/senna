"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.processorToolErrors.processorToolError import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorToolError
    target = ToolTarget(ProcessorTool)
