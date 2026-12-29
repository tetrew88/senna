"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.qtToolErrors.qtToolError import *
from classes.tools.qtTools.qtTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_qtToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the QtToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = QtToolError
    target = ToolTarget(QtTool)
