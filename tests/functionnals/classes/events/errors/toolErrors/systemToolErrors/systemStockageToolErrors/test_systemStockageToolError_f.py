"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.systemStockageToolErrors.systemStockageToolError import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageToolError
    target = ToolTarget(SystemStockageTool)
