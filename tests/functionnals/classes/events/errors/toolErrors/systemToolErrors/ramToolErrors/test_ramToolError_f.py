"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.ramToolErrors.ramToolError import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.ramTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamToolError
    target = ToolTarget(RamTool)
