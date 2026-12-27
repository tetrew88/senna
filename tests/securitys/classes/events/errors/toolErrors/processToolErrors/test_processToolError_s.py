"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.processToolErrors.processToolError import *
from classes.tools.processTools.processTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_processToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessToolError
    target = ToolTarget(ProcessTool)
