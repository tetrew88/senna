"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.systemStockageToolErrors.systemStockageToolError import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageToolError
    target = ToolTarget(SystemStockageTool)
