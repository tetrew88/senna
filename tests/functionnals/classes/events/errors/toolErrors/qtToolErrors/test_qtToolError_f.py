"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.qtToolErrors.qtToolError import *
from classes.tools.qtTools.qtTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_qtToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the QtToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = QtToolError
    target = ToolTarget(QtTool)
