"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.processToolErrors.processToolError import *
from classes.tools.processTools.processTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_processToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessToolError
    target = ToolTarget(ProcessTool)
