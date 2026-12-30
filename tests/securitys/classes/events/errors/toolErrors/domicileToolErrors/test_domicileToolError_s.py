"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.domicileToolErrors.domicileToolError import *
from classes.tools.homeAutomationTools.domicileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileToolError
    target = ToolTarget(DomicileTool)