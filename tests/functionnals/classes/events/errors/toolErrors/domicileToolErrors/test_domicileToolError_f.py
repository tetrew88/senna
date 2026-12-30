"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.domicileToolErrors.domicileToolError import *
from classes.tools.homeAutomationTools.domicileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileToolError
    target = ToolTarget(DomicileTool)