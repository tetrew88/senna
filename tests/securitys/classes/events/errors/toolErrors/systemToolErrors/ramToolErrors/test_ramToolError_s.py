"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.ramToolErrors.ramToolError import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamToolError
    target = ToolTarget(RamTool)
