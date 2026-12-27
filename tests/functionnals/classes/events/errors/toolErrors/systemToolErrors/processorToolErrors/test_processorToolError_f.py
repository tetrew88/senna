"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.processorToolErrors.processorToolError import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorToolError
    target = ToolTarget(ProcessorTool)
